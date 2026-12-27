"""Live model caller adapter. Recorded transport in, handlers out.

The seam item 86 asked for: a model caller that plugs into the
agent_runtime handler map without changing the loop, the validator
gate, or the log shape. No network code lives here. A transport is
any callable taking a request dict and returning text or a dict.
External transports stay refused until Dave approves that call path:
constructing a caller with external True and approved False raises
before any transport runs, and a caller with no transport refuses
every call. Tests drive a recorded fake transport only.

Hidden fact guard, both directions. Outbound prompts are scanned
for forbidden fact text and refused before the transport sees them.
Inbound responses are scanned again and rejected, never returned,
when they carry forbidden text. Context payloads are sanitized
first: hidden fact fields drop out recursively, the hidden fact
count stays. Agents propose, Python validates, only validated
events commit, so model nodes are limited to proposal and prose
nodes. Mechanics, validator, and commit stay deterministic Python.
"""
import copy
import hashlib
import json

from prompt_chain import TEMPLATES, render

MODEL_NODES = ("director", "faction", "npc", "renderer",
               "summarizer", "rubric")
JSON_NODES = ("director", "faction", "npc", "rubric")
HIDDEN_KEYS = {"hiddenInfo", "hiddenFacts", "hiddenFactIds",
               "factTruths", "truth", "secret", "secrets"}


class ModelCallError(Exception):
    """Transport, shape, or approval failure. Never retried here."""


class HiddenLeakError(ModelCallError):
    """Forbidden fact text found outbound or inbound."""


def sanitize(value):
    """Drop hidden fact fields recursively, keep counts and IDs.

    hiddenFactCount survives because prompts may state how many
    facts are withheld. The facts themselves never travel.
    """
    if isinstance(value, dict):
        return {key: sanitize(item) for key, item in value.items()
                if key not in HIDDEN_KEYS}
    if isinstance(value, list):
        return [sanitize(item) for item in value]
    return value


def _scan(text, forbidden, direction):
    for phrase in forbidden:
        if phrase and phrase in text:
            raise HiddenLeakError(
                f"hidden fact text in {direction} model payload")


class RecordedFakeTransport:
    """Replay recorded responses by node, record every request.

    A response value may be text, a dict, or a list consumed in
    order for repeated nodes. An unrecorded node raises, so a test
    can never silently fall through to a live call.
    """

    def __init__(self, responses):
        self.responses = {node: copy.deepcopy(value)
                          for node, value in responses.items()}
        self.requests = []

    def __call__(self, request):
        self.requests.append(copy.deepcopy(request))
        node = request["node"]
        if node not in self.responses:
            raise ModelCallError(f"no recorded response for {node}")
        value = self.responses[node]
        if isinstance(value, list):
            if not value:
                raise ModelCallError(f"recorded responses spent for {node}")
            return value.pop(0)
        return value


class ModelCaller:
    """One approved transport, guarded prompts, parsed responses."""

    def __init__(self, transport=None, model="recorded-fake",
                 external=False, approved=False, forbidden_texts=()):
        if external and not approved:
            raise ModelCallError(
                "external model call needs Dave approval first")
        self.transport = transport
        self.model = model
        self.external = external
        self.forbidden = tuple(text for text in forbidden_texts if text)
        self.calls = []

    def call(self, node, variables):
        """Render, guard, transport, guard again, parse, return.

        Returns a dict for JSON nodes and text for prose nodes.
        The call ledger keeps node and prompt hash only, matching
        the agent_runtime execution log shape.
        """
        if node not in MODEL_NODES:
            raise ModelCallError(f"node {node} stays deterministic")
        if self.transport is None:
            raise ModelCallError("no transport configured, call refused")
        clean = sanitize(copy.deepcopy(variables))
        _scan(json.dumps(clean, sort_keys=True, default=str),
              self.forbidden, "outbound")
        result = render(node, clean)
        if not result["ok"]:
            raise ModelCallError(
                f"missing prompt variables for {node}: {result['missing']}")
        prompt = result["prompt"]
        _scan(prompt, self.forbidden, "outbound")
        request = {"node": node, "model": self.model,
                   "template": node if node in TEMPLATES else None,
                   "prompt": prompt,
                   "promptHash": hashlib.sha256(
                       prompt.encode("utf-8")).hexdigest()[:12]}
        try:
            response = self.transport(request)
        except ModelCallError:
            raise
        except Exception as error:
            raise ModelCallError(f"transport failed for {node}: {error}")
        self.calls.append({"node": node, "model": self.model,
                           "promptHash": request["promptHash"]})
        text = response if isinstance(response, str) else json.dumps(
            response, sort_keys=True)
        _scan(text, self.forbidden, "inbound")
        if node in JSON_NODES:
            if isinstance(response, dict):
                return response
            try:
                parsed = json.loads(text)
            except ValueError:
                raise ModelCallError(f"model reply for {node} is not JSON")
            if not isinstance(parsed, dict):
                raise ModelCallError(f"model reply for {node} is not an object")
            return parsed
        return text

    def handler(self, node):
        """agent_runtime handler for one node.

        Proposal nodes return the parsed reply as log detail and
        mutate nothing: the validator still gates every event.
        Renderer and summarizer set their prose fields, as the
        deterministic handlers do. A blocked leak withholds the
        prose instead of crashing the loop or printing the fact.
        """
        if node not in MODEL_NODES:
            raise ModelCallError(f"node {node} stays deterministic")

        def handle(current_node, ctx):
            from agent_runtime import prompt_variables
            try:
                reply = self.call(current_node,
                                  prompt_variables(current_node, ctx))
            except HiddenLeakError:
                if current_node == "renderer":
                    ctx["rendered"] = "[withheld]"
                if current_node == "summarizer":
                    ctx["summary"] = "[withheld]"
                return {"model": self.model, "leakBlocked": True}
            if current_node == "renderer":
                ctx["rendered"] = reply
                return {"model": self.model, "chars": len(reply)}
            if current_node == "summarizer":
                ctx["summary"] = reply
                return {"model": self.model, "summary": reply}
            if current_node == "rubric":
                verdict = reply.get("verdict")
                if verdict not in ("accept", "revise", "reject"):
                    raise ModelCallError("rubric verdict missing or unknown")
                return {"model": self.model, "verdict": verdict,
                        "score": reply.get("score")}
            proposals = reply.get("proposals") or []
            return {"model": self.model, "proposals": len(proposals),
                    "replyKeys": sorted(reply)}

        return handle

    def handlers(self, nodes=MODEL_NODES):
        return {node: self.handler(node) for node in nodes}


def main():
    fake = RecordedFakeTransport(
        {"renderer": "The clerk counts the toll twice, then nods."})
    caller = ModelCaller(transport=fake)
    text = caller.call("renderer", {
        "events": "[]", "visible_facts": "toll paid",
        "scene_packet": "{}", "campaign_state": "{}", "quest": "toll",
        "hidden_count": 1, "action": "pay", "modifier": 5,
        "difficulty": 10, "faction": "none", "standing": 0, "heat": 0,
        "npc": "none", "location": "toll gate", "event_log": "[]",
        "component": "runtime event"})
    print(json.dumps({"rendered": text, "calls": caller.calls}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
