from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent
from typing import Any

from .frontmatter_io import save_markdown


FOLDERS = [
    "00_System",
    "01_Rules/Resources",
    "01_Rules/Attributes",
    "01_Rules/Skills",
    "01_Rules/Abilities",
    "01_Rules/Triggers",
    "02_World/Realms",
    "02_World/Regions",
    "02_World/Locations",
    "03_Factions",
    "04_Characters/NPCs",
    "04_Characters/Premade Characters",
    "05_Player/Traits",
    "05_Player/Items",
    "06_Campaigns/Active Campaign",
    "07_Indexes",
    "08_Templates",
    "09_Exports",
    "99_Sidecar",
]


@dataclass(frozen=True)
class NoteSpec:
    path: str
    metadata: dict[str, Any]
    content: str


@dataclass(frozen=True)
class RawFileSpec:
    path: str
    text: str


def ensure_folders(vault_root: Path) -> None:
    for folder in FOLDERS:
        (vault_root / folder).mkdir(parents=True, exist_ok=True)


def seed_full_vault(vault_root: Path, *, overwrite: bool = False) -> dict[str, int]:
    """Create the Vantarum Hive starter vault content."""

    vault_root = vault_root.resolve()
    ensure_folders(vault_root)

    written = 0
    skipped = 0

    for note in _all_notes():
        path = vault_root / note.path
        if path.exists() and not overwrite:
            skipped += 1
            continue
        save_markdown(path, note.metadata, note.content)
        written += 1

    for raw_file in _template_files():
        path = vault_root / raw_file.path
        if path.exists() and not overwrite:
            skipped += 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_clean(raw_file.text), encoding="utf-8")
        written += 1

    return {"written": written, "skipped": skipped}


def seed_minimal_notes(vault_root: Path) -> None:
    """Backward-compatible alias for older drafts of the sidecar."""

    seed_full_vault(vault_root)


def _all_notes() -> list[NoteSpec]:
    notes: list[NoteSpec] = []
    notes.extend(_system_notes())
    notes.extend(_resources())
    notes.extend(_attributes())
    notes.extend(_skills())
    notes.extend(_abilities())
    notes.extend(_triggers())
    notes.extend(_realms())
    notes.extend(_regions())
    notes.extend(_locations())
    notes.extend(_npcs())
    notes.extend(_factions())
    notes.extend(_traits())
    notes.extend(_items())
    notes.extend(_campaign_notes())
    notes.extend(_indexes())
    return notes


def _meta(
    object_id: str,
    object_type: str,
    name: str,
    *,
    status: str = "ready",
    known: bool = True,
    voyage: bool = True,
    bespoke: bool = True,
    tags: list[str] | None = None,
) -> dict[str, Any]:
    base_tags = [f"vantarum/{object_type}"]
    if tags:
        base_tags.extend(tag for tag in tags if tag not in base_tags)

    return {
        "id": object_id,
        "type": object_type,
        "name": name,
        "status": status,
        "known": known,
        "export": {"voyage": voyage, "bespoke": bespoke},
        "tags": base_tags,
    }


def _clean(text: str) -> str:
    return dedent(text).strip() + "\n"


def _bullets(values: list[str], *, indent: str = "                ") -> str:
    return ("\n" + indent).join(f"- {value}" for value in values)


def _code_bullets(values: list[str], *, indent: str = "                ") -> str:
    return ("\n" + indent).join(f"- `{value}`" for value in values)


def _system_notes() -> list[NoteSpec]:
    return [
        NoteSpec(
            "00_System/Vantarum Hive Overview.md",
            _meta(
                "system.vantarum_hive_overview",
                "config",
                "Vantarum Hive Overview",
                voyage=False,
                tags=["vantarum/system"],
            ),
            _clean(
                """
                # Vantarum Hive

                Vantarum Hive is an industrial science-fiction RPG setting built around faction pressure, bad air, debt, salvage, black clinics, failed infrastructure, and brittle hope.

                The vault is the canonical authoring source.

                JSON exports are generated from this vault.
                """
            ),
        ),
        NoteSpec(
            "00_System/Schema Notes.md",
            _meta(
                "system.schema_notes",
                "config",
                "Schema Notes",
                voyage=False,
                tags=["vantarum/system", "vantarum/schema"],
            ),
            _clean(
                """
                # Schema Notes

                Every game object gets one Markdown file.

                ## Baseline Object Metadata

                ```yaml
                id: stable.machine_id
                type: object_type
                name: Human Name
                status: draft
                known: false
                export:
                  voyage: true
                  bespoke: true
                tags:
                  - vantarum/type
                ```

                ## Relationship Pattern

                Humans get wiki links. Machines get stable IDs.

                ```yaml
                region: "[[Redmarket]]"
                regionId: region.redmarket
                ```
                """
            ),
        ),
        NoteSpec(
            "00_System/Validation Checklist.md",
            _meta(
                "system.validation_checklist",
                "config",
                "Validation Checklist",
                voyage=False,
                tags=["vantarum/system", "vantarum/validation"],
            ),
            _clean(
                """
                # Validation Checklist

                Before a session or export:

                - Run the Python validator.
                - Confirm all IDs are stable and unique.
                - Confirm every relationship ID points to an existing note.
                - Confirm player-facing notes do not reveal hidden information.
                - Confirm Dataview dashboards show expected draft and ready objects.
                - Compile the runtime bundle after validation passes.
                """
            ),
        ),
        NoteSpec(
            "00_System/Referee Guide.md",
            _meta(
                "system.referee_guide",
                "config",
                "Referee Guide",
                voyage=False,
                tags=["vantarum/system", "vantarum/referee"],
            ),
            _clean(
                """
                # Referee Guide

                Vantarum Hive play should feel pressured, material, factional, and immediate.

                ## Use Pressure First

                If the table stalls, advance a pressure clock, bring a faction agent on screen, or make the air worse.

                ## Make Every Deal Cost Something

                The city sells heat, clean air, movement, legal mercy, medical care, and memory.

                ## Keep Secrets Local

                Hidden information belongs in `hiddenInfo` frontmatter and GM-facing callouts, never in player-facing quickstarts.
                """
            ),
        ),
        NoteSpec(
            "00_System/Player Quickstart.md",
            _meta(
                "system.player_quickstart",
                "config",
                "Player Quickstart",
                voyage=False,
                tags=["vantarum/system", "vantarum/player"],
            ),
            _clean(
                """
                # Player Quickstart

                You live in Vantarum Hive, a vertical industrial city where heat, air, law, and safety are never free.

                Your character needs allies, tools, leverage, and enough nerve to survive the next job.

                ## Core Resources

                - [[wounds]] track real harm.
                - [[stamina]] tracks exertion and breath.
                - [[morale]] tracks nerve and social pressure.
                - [[focus]] tracks concentration and mental strain.

                ## Play Loop

                1. Take a job or answer a pressure.
                2. Navigate faction demands.
                3. Risk resources to get leverage.
                4. Decide who pays when the city pushes back.
                """
            ),
        ),
        NoteSpec(
            "00_System/Export Notes.md",
            _meta(
                "system.export_notes",
                "config",
                "Export Notes",
                voyage=False,
                tags=["vantarum/system", "vantarum/export"],
            ),
            _clean(
                """
                # Export Notes

                Voyage JSON is an export target, not the source of truth.

                The bespoke runtime bundle preserves stable IDs, Markdown bodies, and hidden GM material for agent-facing runtime support.

                The Voyage-shaped export strips Obsidian-only fields and normalizes wiki links to readable names.
                """
            ),
        ),
        NoteSpec(
            "00_System/Agent Operating Notes.md",
            _meta(
                "system.agent_operating_notes",
                "config",
                "Agent Operating Notes",
                voyage=False,
                tags=["vantarum/system", "vantarum/agent"],
            ),
            _clean(
                """
                # Agent Operating Notes

                Use frontmatter for structured fields.

                Use the Markdown body for lore, hidden notes, examples, play procedures, and GM-facing guidance.

                Never reveal hidden information unless the campaign state says it has been discovered.

                Prefer stable IDs for engine operations.

                Prefer wiki links for human navigation.
                """
            ),
        ),
    ]


def _resources() -> list[NoteSpec]:
    resources = [
        (
            "wounds",
            "#ef4444",
            0,
            0,
            True,
            "Wounds represent real physical harm.",
            "bullets, blades, burns, crushing force, toxin injury, blood loss, severe falls, mauling, and trauma severe enough to threaten survival",
        ),
        (
            "stamina",
            "#f59e0b",
            1,
            3,
            False,
            "Stamina represents breath, exertion, movement pressure, muscle strain, and short-term physical capacity.",
            "climbing, sprinting, hauling, bracing, forcing doors, and moving under bad air",
        ),
        (
            "morale",
            "#3b82f6",
            1,
            2,
            False,
            "Morale represents nerve, composure, courage, confidence, and the ability to act while threatened or humiliated.",
            "fear, shame, intimidation, public pressure, isolation, and faction threats",
        ),
        (
            "focus",
            "#a855f7",
            1,
            2,
            False,
            "Focus represents mental bandwidth, technical concentration, investigative clarity, memory discipline, and resistance to wyrd pressure.",
            "technical work, reading a scene, staying sharp, remembering procedures, and resisting psychic static",
        ),
        (
            "heat",
            "#fb7185",
            0,
            0,
            False,
            "Heat is a draft pressure clock for official attention, alarms, warrants, patrol response, and faction scrutiny.",
            "campaign pressure rather than character injury",
        ),
        (
            "toxicity",
            "#22c55e",
            0,
            0,
            False,
            "Toxicity is a draft pressure clock for poison load, chemical exposure, and sump contamination.",
            "environmental accumulation rather than wounds",
        ),
    ]

    notes: list[NoteSpec] = []
    for name, color, recharge, rest_multiplier, is_health, summary, use_for in resources:
        status = "ready" if name in {
            "wounds", "stamina", "morale", "focus"} else "draft"
        voyage = name in {"wounds", "stamina", "morale", "focus"}
        if name == "wounds":
            body = _clean(
                f"""
                # {name.title()}

                {summary}

                ## Use For

                Use wounds for {use_for}.

                ## Do Not Use Wounds For

                - Ordinary fatigue
                - Fear
                - Confusion
                - Social pressure
                - Exertion without real injury
                """
            )
        else:
            body = _clean(
                f"""
                # {name.title()}

                {summary}

                ## Use For

                Use {name} for {use_for}.

                ## Do Not Confuse With Wounds

                Wounds are reserved for real physical harm. {name.title()} should not absorb injury unless the referee explicitly converts harm into that pressure.
                """
            )
        notes.append(
            NoteSpec(
                f"01_Rules/Resources/{name}.md",
                _meta(
                    f"resource.{name}",
                    "resource",
                    name,
                    status=status,
                    known=True,
                    voyage=voyage,
                    tags=["resource/character" if voyage else "resource/pressure"],
                )
                | {
                    "initialValue": 4 if voyage else 0,
                    "maxValue": 4 if voyage else 6,
                    "rechargeRate": recharge,
                    "restRechargeMultiplier": rest_multiplier,
                    "color": color,
                    "gainPerLevel": 1 if voyage else 0,
                    "isHealth": is_health,
                    "resourceClass": "character_resource" if voyage else "pressure_clock",
                },
                body,
            )
        )
    return notes


def _attributes() -> list[NoteSpec]:
    rows = [
        ("movement", "Movement", "Mv", "[[stamina]]", "resource.stamina",
         "speed, footwork, climbing, and crossing bad terrain"),
        ("weapon_skill", "Weapon Skill", "WS",
         "[[stamina]]", "resource.stamina", "close-quarters control, melee timing, and weapon discipline"),
        ("ballistic_skill", "Ballistic Skill", "BS",
         "[[focus]]", "resource.focus", "aim, firing discipline, and ranged pressure"),
        ("strength", "Strength", "S", "[[stamina]]", "resource.stamina",
         "force, hauling, grappling, and mechanical leverage"),
        ("toughness", "Toughness", "T",
         "[[wounds]]", "resource.wounds", "resilience, shock resistance, and bodily grit"),
        ("wounds", "Wounds", "W", "[[wounds]]", "resource.wounds",
         "survivability and how much real harm a character can endure"),
        ("initiative", "Initiative", "I", "[[focus]]", "resource.focus",
         "reaction speed, threat recognition, and first movement"),
        ("attacks", "Attacks", "A", "[[stamina]]", "resource.stamina",
         "follow-through, tempo, and pressure in a fight"),
        ("leadership", "Leadership", "Ld",
         "[[morale]]", "resource.morale", "command presence, coordination, and credibility"),
        ("cool", "Cool", "Cl", "[[morale]]", "resource.morale",
         "nerve under fire, composure, and resistance to panic"),
        ("willpower", "Willpower", "WP", "[[focus]]", "resource.focus",
         "mental resistance, stubbornness, and psychic discipline"),
        ("intellect", "Intellect", "Int",
         "[[focus]]", "resource.focus", "analysis, technical reasoning, memory, and diagnosis"),
    ]

    notes: list[NoteSpec] = []
    for name, display_name, short_name, resource_link, resource_id, description in rows:
        notes.append(
            NoteSpec(
                f"01_Rules/Attributes/{name}.md",
                _meta(f"attribute.{name}", "attribute", name)
                | {
                    "displayName": display_name,
                    "shortName": short_name,
                    "defaultValue": 3,
                    "maxStartingValue": 5,
                    "lowThreshold": 2,
                    "modifiesResource": resource_link,
                    "modifiesResourceId": resource_id,
                    "modifierAmount": 1,
                },
                _clean(
                    f"""
                    # {display_name}

                    {display_name} measures {description}.
                    """
                ),
            )
        )
    return notes


def _skills() -> list[NoteSpec]:
    rows = [
        ("Clamber", "utility", "movement", "skill/agility",
         "Climb ladders, ducts, scaffold, cable bundles, gantries, and broken industrial walls without losing speed or control."),
        ("Dodge", "combat", "initiative", "skill/combat",
         "Move before the harm lands: ducking shock mauls, diving through steam, or reading the muzzle shift."),
        ("Lie Low", "utility", "cool", "skill/stealth",
         "Disappear into work crowds, ration queues, duct shadow, and bureaucratic noise until the heat passes."),
        ("Overwatch", "combat", "ballistic_skill", "skill/combat",
         "Hold a firing line, cover an ally, and punish exposed movement through a watched lane."),
        ("Medicae", "utility", "intellect", "skill/medical",
         "Patch bleeding, identify bad chems, stabilize broken bodies, and bargain with black-clinic procedure."),
        ("Savvy Trader", "utility", "leadership", "skill/social",
         "Read prices, spot desperation, judge counterfeit goods, and make a deal hurt someone else first."),
        ("Heat Sink", "utility", "toughness", "skill/hazard",
         "Vent body heat, pace exertion, and survive furnace districts without losing capacity too quickly."),
        ("Chem Resilience", "utility", "toughness", "skill/hazard",
         "Endure fumes, purge toxins, identify dose symptoms, and keep moving through dirty air."),
        ("Hazard Scan", "utility", "intellect", "skill/technical",
         "Read warning signs, pressure gauges, cable hum, chemical color, and unsafe shortcuts before they bite."),
    ]

    notes: list[NoteSpec] = []
    for name, skill_type, attribute, tag, summary in rows:
        object_id = f"skill.{_slug(name)}"
        notes.append(
            NoteSpec(
                f"01_Rules/Skills/{name}.md",
                _meta(object_id, "skill", name, tags=[tag])
                | {
                    "skillType": skill_type,
                    "attribute": attribute,
                    "attributeId": f"attribute.{attribute}",
                    "startingItems": [],
                },
                _clean(
                    f"""
                    # {name}

                    {summary}

                    ## Use When

                    - The obstacle directly matches this skill's procedure.
                    - Failure would create pressure, cost, exposure, or harm.
                    - The character's training matters more than raw luck.
                    """
                ),
            )
        )
    return notes


def _abilities() -> list[NoteSpec]:
    rows = [
        (
            "Brace for Impact",
            ["attribute.toughness", "skill.dodge"],
            1,
            2,
            "Reduce the cost of one incoming physical pressure by bracing, rolling, or catching the force on armor and muscle.",
        ),
        (
            "Jury Rig",
            ["attribute.intellect", "skill.hazard_scan"],
            1,
            1,
            "Turn scrap, cable, clamps, and bad ideas into a temporary tool that works long enough to matter.",
        ),
        (
            "Iron Nerve",
            ["attribute.cool", "resource.morale"],
            1,
            2,
            "Hold your ground under threat, humiliation, alarm, or public pressure when most people flinch.",
        ),
        (
            "Black Clinic Hands",
            ["skill.medicae", "attribute.intellect"],
            2,
            3,
            "Stabilize a patient with ugly tools, incomplete supplies, and no legal permission to fail.",
        ),
    ]

    return [
        NoteSpec(
            f"01_Rules/Abilities/{name}.md",
            _meta(f"ability.{_slug(name)}", "ability", name)
            | {
                "description": description,
                "requirements": requirements,
                "bonus": bonus,
                "cooldown": cooldown,
            },
            _clean(
                f"""
                # {name}

                {description}

                ## Requirements

                {_code_bullets(requirements)}
                """
            ),
        )
        for name, requirements, bonus, cooldown, description in rows
    ]


def _triggers() -> list[NoteSpec]:
    rows = [
        (
            "Heat Spike",
            ["public violence", "alarm tripped", "checkpoint bypassed"],
            ["increase resource.heat by 1", "introduce Municipal Enclosure attention"],
            "increase_pressure('resource.heat', 1); flag('municipal_attention')",
            True,
        ),
        (
            "Bad Air Bloom",
            ["sealed space", "broken vent", "chemical fire"],
            ["test Chem Resilience", "increase toxicity pressure"],
            "call_for_skill('skill.chem_resilience'); increase_pressure('resource.toxicity', 1)",
            True,
        ),
        (
            "Debt Marker Due",
            ["session start", "failed bargain", "Ledger Guild clock fills"],
            ["call in a debt", "offer a costly favor"],
            "surface_faction('faction.ledger_guild'); create_complication('debt_marker')",
            False,
        ),
    ]

    return [
        NoteSpec(
            f"01_Rules/Triggers/{name}.md",
            _meta(f"trigger.{_slug(name)}", "trigger", name)
            | {
                "conditions": conditions,
                "effects": effects,
                "script": script,
                "recurring": recurring,
            },
            _clean(
                f"""
                # {name}

                ## Conditions

                {_bullets(conditions)}

                ## Effects

                {_bullets(effects)}
                """
            ),
        )
        for name, conditions, effects, script, recurring in rows
    ]


def _realms() -> list[NoteSpec]:
    return [
        NoteSpec(
            "02_World/Realms/Vantarum Hive.md",
            _meta("realm.vantarum_hive", "realm", "Vantarum Hive")
            | {
                "basicInfo": "The vertical industrial city where clean air, heat, law, debt, and space are sold as privileges.",
            },
            _clean(
                """
                # Vantarum Hive

                A vertical industrial city of furnace districts, markets, spires, underworks, sump canals, and forgotten infrastructure.
                """
            ),
        )
    ]


def _regions() -> list[NoteSpec]:
    rows = [
        (
            "Redmarket",
            "region.redmarket",
            1,
            -1,
            ["[[Ledger Guild]]", "[[Municipal Enclosure]]", "[[Null Cartel]]"],
            ["faction.ledger_guild", "faction.municipal_enclosure",
                "faction.null_cartel"],
            "A crowded trade region where everything has two prices and every witness has a buyer.",
            "The old drainage tunnels under Redmarket are used to move medicine, fugitives, and bodies.",
        ),
        (
            "Furnace Belt",
            "region.furnace_belt",
            -1,
            0,
            ["[[Helix Furnace Combine]]", "[[Free Coil Union]]",
                "[[Bone Dust Reclaimers]]"],
            ["faction.helix_furnace_combine", "faction.free_coil_union",
                "faction.bone_dust_reclaimers"],
            "A heat-scarred belt of furnaces, conveyors, salvage yards, and worker barracks.",
            "Several furnace pressure reports are falsified to hide imminent structural failure.",
        ),
        (
            "Spireline",
            "region.spireline",
            0,
            2,
            ["[[Spire Regents]]", "[[Velvet Circuit]]", "[[Chrome Sepulcher]]"],
            ["faction.spire_regents", "faction.velvet_circuit",
                "faction.chrome_sepulcher"],
            "A vertical transit and privilege corridor where elevation is law made visible.",
            "A maintenance shaft gives service crews access to private regent lifts during power dips.",
        ),
        (
            "Gravewater Sump",
            "region.gravewater_sump",
            -2,
            -2,
            ["[[Gravewater Kin]]", "[[Null Cartel]]"],
            ["faction.gravewater_kin", "faction.null_cartel"],
            "A drowned underworks of black canals, rusted sluices, bone docks, and poisoned salvage.",
            "The sump level is being managed deliberately to expose something buried below the old lock gates.",
        ),
    ]

    return [
        NoteSpec(
            f"02_World/Regions/{name}.md",
            _meta(object_id, "region", name)
            | {
                "basicInfo": basic_info,
                "x": x,
                "y": y,
                "realm": "[[Vantarum Hive]]",
                "realmId": "realm.vantarum_hive",
                "factions": factions,
                "factionIds": faction_ids,
                "hiddenInfo": hidden_info,
                "imageUrl": "",
            },
            _clean(
                f"""
                # {name}

                {basic_info}

                ## Public Texture

                The district is useful because it gives the crew somewhere concrete to bargain, hide, bleed, and make hard choices.

                ## Hidden Info

                > [!secret]
                > {hidden_info}
                """
            ),
        )
        for name, object_id, x, y, factions, faction_ids, basic_info, hidden_info in rows
    ]


def _locations() -> list[NoteSpec]:
    rows = [
        (
            "Toll Gate 17-Black",
            "location.toll_gate_17_black",
            "Redmarket",
            "region.redmarket",
            2,
            -1,
            ["[[Municipal Enclosure]]", "[[Ledger Guild]]"],
            ["faction.municipal_enclosure", "faction.ledger_guild"],
            ["checkpoint", "chain barriers", "bribe window", "red ledger marks"],
            "A municipal checkpoint where papers, bribes, bodies, and lies are weighed under bad lamps.",
            "The scanner can be bypassed from the clerk booth if the old punch-card relay is still connected.",
        ),
        (
            "Furnace Nine",
            "location.furnace_nine",
            "Furnace Belt",
            "region.furnace_belt",
            -1,
            0,
            ["[[Helix Furnace Combine]]",
                "[[Free Coil Union]]", "[[Helix Ascendants]]"],
            ["faction.helix_furnace_combine",
                "faction.free_coil_union", "faction.helix_ascendants"],
            ["furnace", "red gantries", "heat shimmer", "quota sirens"],
            "A roaring furnace complex where heat contracts, worker discipline, and failing pressure systems keep the district alive.",
            "Furnace Nine is running hotter than the safety logs admit, and the emergency bleed valves have been stripped for parts.",
        ),
        (
            "Velvet Switchyard",
            "location.velvet_switchyard",
            "Spireline",
            "region.spireline",
            0,
            2,
            ["[[Velvet Circuit]]", "[[Spire Regents]]"],
            ["faction.velvet_circuit", "faction.spire_regents"],
            ["signal relays", "velvet cables", "black switches", "private lifts"],
            "A transit-switching room where illicit routing keys move bodies, data, and contraband between social layers.",
            "One relay bank still answers to a dead regent's private access phrase.",
        ),
        (
            "Sepulcher Vault",
            "location.sepulcher_vault",
            "Spireline",
            "region.spireline",
            1,
            2,
            ["[[Chrome Sepulcher]]", "[[Spire Regents]]"],
            ["faction.chrome_sepulcher", "faction.spire_regents"],
            ["chrome reliquaries", "cold lamps",
                "implant vault", "silent orderlies"],
            "A polished reliquary clinic where flesh, debt, memory, and chrome are arranged into devotional accounting.",
            "Some stored implants contain recorded confessions from clients who are still publicly alive.",
        ),
        (
            "Chain Choir House",
            "location.chain_choir_house",
            "Redmarket",
            "region.redmarket",
            1,
            -2,
            ["[[Chain Choir]]", "[[Municipal Enclosure]]"],
            ["faction.chain_choir", "faction.municipal_enclosure"],
            ["chain bells", "work hymns", "ration pews", "rusted pulpit"],
            "A labor chapel and mutual-aid hall where songs organize crews faster than orders do.",
            "The old bell chain doubles as a message line into three sealed furnace shafts.",
        ),
        (
            "Null Exchange",
            "location.null_exchange",
            "Redmarket",
            "region.redmarket",
            2,
            -2,
            ["[[Null Cartel]]", "[[Ledger Guild]]"],
            ["faction.null_cartel", "faction.ledger_guild"],
            ["blank signs", "quiet brokers", "sealed packets", "memory stalls"],
            "A market-within-a-market where names, records, access phrases, and inconvenient memories disappear for a price.",
            "The Exchange keeps a duplicate of every erased record in a cold safe behind a fishmonger stall.",
        ),
        (
            "Red Ledger Countinghouse",
            "location.red_ledger_countinghouse",
            "Redmarket",
            "region.redmarket",
            1,
            -1,
            ["[[Ledger Guild]]"],
            ["faction.ledger_guild"],
            ["red ledgers", "abacus chains", "receipt shrines", "armed clerks"],
            "A fortified accounting house where debt is recorded with ritual care and enforced with practical cruelty.",
            "The oldest ledger pages are written on ration paper signed by the first municipal wardens.",
        ),
        (
            "Regent Lift Terminus",
            "location.regent_lift_terminus",
            "Spireline",
            "region.spireline",
            0,
            3,
            ["[[Spire Regents]]", "[[Velvet Circuit]]"],
            ["faction.spire_regents", "faction.velvet_circuit"],
            ["private lift", "armed valets", "white tile", "altitude permits"],
            "A guarded lift terminus where class privilege is checked by seal, bloodline, and breath allowance.",
            "A service crawl behind the air scrubbers bypasses the public seal reader.",
        ),
        (
            "Union Boltroom",
            "location.union_boltroom",
            "Furnace Belt",
            "region.furnace_belt",
            -2,
            0,
            ["[[Free Coil Union]]", "[[Helix Furnace Combine]]"],
            ["faction.free_coil_union", "faction.helix_furnace_combine"],
            ["bolt crates", "strike maps", "shared masks", "welded doors"],
            "A hidden union room inside an abandoned bolt store where workers plan stoppages, escapes, and repairs no one approved.",
            "The Boltroom has a working pressure map that proves Helix negligence.",
        ),
        (
            "Gravewater Lock",
            "location.gravewater_lock",
            "Gravewater Sump",
            "region.gravewater_sump",
            -2,
            -3,
            ["[[Gravewater Kin]]", "[[Null Cartel]]"],
            ["faction.gravewater_kin", "faction.null_cartel"],
            ["black water", "bone docks", "sluice chains", "fog lamps"],
            "A sump lock where salvage boats, bodies, and old promises move under fog and hooklight.",
            "The lock teeth can be set to drain a forgotten lower chamber for exactly thirteen minutes.",
        ),
        (
            "Ash Sieve Yard",
            "location.ash_sieve_yard",
            "Furnace Belt",
            "region.furnace_belt",
            -3,
            -1,
            ["[[Bone Dust Reclaimers]]", "[[Helix Furnace Combine]]"],
            ["faction.bone_dust_reclaimers", "faction.helix_furnace_combine"],
            ["ash piles", "bone sifters", "gray tarps", "salvage carts"],
            "A draft expansion salvage yard where ash, bone, slag, and lost work orders are sifted for value.",
            "One ash hill contains stamped Helix evidence from a purge that officially never happened.",
        ),
    ]

    notes: list[NoteSpec] = []
    for (
        name,
        object_id,
        region,
        region_id,
        x,
        y,
        factions,
        faction_ids,
        visual_tags,
        basic_info,
        hidden_info,
    ) in rows:
        notes.append(
            NoteSpec(
                f"02_World/Locations/{name}.md",
                _meta(object_id, "location", name)
                | {
                    "basicInfo": basic_info,
                    "x": x,
                    "y": y,
                    "radius": 10,
                    "region": f"[[{region}]]",
                    "regionId": region_id,
                    "complexityType": "complex",
                    "detailType": "detailed",
                    "areas": {},
                    "factions": factions,
                    "factionIds": faction_ids,
                    "visualTags": visual_tags,
                    "hiddenInfo": hidden_info,
                },
                _clean(
                    f"""
                    # {name}

                    {basic_info}

                    ## Scene Pressures

                    - Witnesses
                    - Bad air
                    - Faction demand
                    - Time pressure
                    - Something expensive breaking at the worst possible moment

                    ## Hidden Info

                    > [!secret]
                    > {hidden_info}
                    """
                ),
            )
        )
    return notes


def _npcs() -> list[NoteSpec]:
    rows = [
        ("Marta Helix", "npc.marta_helix", "Helix Furnace Combine", "faction.helix_furnace_combine", "Furnace Nine",
         "location.furnace_nine", "Combine contract matriarch", "Marta knows the furnace numbers are worse than her public threats imply."),
        ("Sable Venn", "npc.sable_venn", "Velvet Circuit", "faction.velvet_circuit", "Velvet Switchyard", "location.velvet_switchyard",
         "routing broker", "Sable sells access to both rebels and regents, but keeps one route for herself."),
        ("Prior Chrome", "npc.prior_chrome", "Chrome Sepulcher", "faction.chrome_sepulcher", "Sepulcher Vault",
         "location.sepulcher_vault", "implant prior", "The Prior can identify clients by the way their implants pray at idle."),
        ("Cantor Pask", "npc.cantor_pask", "Chain Choir", "faction.chain_choir", "Chain Choir House", "location.chain_choir_house",
         "labor cantor", "Pask can call a strike with a hymn no enforcer recognizes until too late."),
        ("No-Face Kel", "npc.no_face_kel", "Null Cartel", "faction.null_cartel", "Null Exchange",
         "location.null_exchange", "record broker", "Kel's blank mask hides a municipal seal tattoo."),
        ("Auditor Rusk", "npc.auditor_rusk", "Ledger Guild", "faction.ledger_guild", "Red Ledger Countinghouse",
         "location.red_ledger_countinghouse", "debt auditor", "Rusk knows which debts are forged and which forgeries are load-bearing."),
        ("Marshal Drem", "npc.marshal_drem", "Municipal Enclosure", "faction.municipal_enclosure", "Toll Gate 17-Black",
         "location.toll_gate_17_black", "checkpoint marshal", "Drem's bribe ledger is hidden in an evidence locker marked as spoiled medicine."),
        ("Regent Sol", "npc.regent_sol", "Spire Regents", "faction.spire_regents", "Regent Lift Terminus",
         "location.regent_lift_terminus", "minor spire regent", "Sol's household is poorer than its altitude permits suggest."),
        ("Coil Mother Jan", "npc.coil_mother_jan", "Free Coil Union", "faction.free_coil_union", "Union Boltroom",
         "location.union_boltroom", "union organizer", "Jan is keeping one sabotage plan sealed until Helix crosses a line."),
        ("Nessa Gravetide", "npc.nessa_gravetide", "Gravewater Kin", "faction.gravewater_kin", "Gravewater Lock",
         "location.gravewater_lock", "sump navigator", "Nessa knows which bodies came downstream alive."),
        ("Toma Bone-Dust", "npc.toma_bone_dust", "Bone Dust Reclaimers", "faction.bone_dust_reclaimers", "Ash Sieve Yard",
         "location.ash_sieve_yard", "ash boss", "Toma is selling proof of a Helix purge one spoonful at a time."),
        ("Ilyra Helix-White", "npc.ilyra_helix_white", "Helix Ascendants", "faction.helix_ascendants", "Furnace Nine",
         "location.furnace_nine", "ascendant heir", "Ilyra wants Furnace Nine to fail publicly enough to justify a new order."),
    ]

    notes: list[NoteSpec] = []
    for name, object_id, faction, faction_id, location, location_id, role, hidden_info in rows:
        notes.append(
            NoteSpec(
                f"04_Characters/NPCs/{name}.md",
                _meta(object_id, "npc", name)
                | {
                    "role": role,
                    "faction": f"[[{faction}]]",
                    "factionId": faction_id,
                    "location": f"[[{location}]]",
                    "locationId": location_id,
                    "hiddenInfo": hidden_info,
                },
                _clean(
                    f"""
                    # {name}

                    {name} is a {role} tied to [[{faction}]] and usually found near [[{location}]].

                    ## At The Table

                    Give them a concrete demand, a visible tell, and one thing they cannot afford to lose.

                    ## Hidden Info

                    > [!secret]
                    > {hidden_info}
                    """
                ),
            )
        )
    return notes


def _factions() -> list[NoteSpec]:
    rows = [
        ("Helix Furnace Combine", "faction.helix_furnace_combine", "major", "Furnace Nine", "location.furnace_nine", "Marta Helix", "npc.marta_helix", ["furnace output", "worker discipline", "industrial control"], ["[[Free Coil Union]]", "[[Helix Ascendants]]"], [
         "faction.free_coil_union", "faction.helix_ascendants"], "Red-black furnace seals, heat-scarred enforcers, production ledgers.", "Their production ledgers are failing faster than the public records admit.", "ready", True, True),
        ("Velvet Circuit", "faction.velvet_circuit", "minor", "Velvet Switchyard", "location.velvet_switchyard", "Sable Venn", "npc.sable_venn", ["access", "secrets", "social routing"], ["[[Spire Regents]]", "[[Null Cartel]]"], [
         "faction.spire_regents", "faction.null_cartel"], "Soft gloves, black switch keys, velvet-wrapped cables.", "They maintain a private lift route no regent can audit.", "ready", True, True),
        ("Chrome Sepulcher", "faction.chrome_sepulcher", "minor", "Sepulcher Vault", "location.sepulcher_vault", "Prior Chrome", "npc.prior_chrome", ["augmentation", "devotion", "profitable repair"], [
         "[[Spire Regents]]", "[[Gravewater Kin]]"], ["faction.spire_regents", "faction.gravewater_kin"], "Chrome reliquaries, cold incense, surgical hymns.", "They archive client confessions inside recovered implants.", "ready", True, True),
        ("Chain Choir", "faction.chain_choir", "minor", "Chain Choir House", "location.chain_choir_house", "Cantor Pask", "npc.cantor_pask", ["mutual aid", "work songs", "collective memory"], ["[[Municipal Enclosure]]", "[[Helix Furnace Combine]]"], [
         "faction.municipal_enclosure", "faction.helix_furnace_combine"], "Chain bells, chorus signals, ration pews, calloused hands.", "Their hymns encode routes through sealed maintenance shafts.", "ready", True, True),
        ("Null Cartel", "faction.null_cartel", "major", "Null Exchange", "location.null_exchange", "No-Face Kel", "npc.no_face_kel", ["erasure", "deniability", "controlled absence"], ["[[Ledger Guild]]", "[[Velvet Circuit]]"], [
         "faction.ledger_guild", "faction.velvet_circuit"], "Blank masks, unsigned receipts, silent brokers.", "They keep duplicates of records they are paid to erase.", "ready", True, True),
        ("Ledger Guild", "faction.ledger_guild", "major", "Red Ledger Countinghouse", "location.red_ledger_countinghouse", "Auditor Rusk", "npc.auditor_rusk", ["debt", "record keeping", "enforceable truth"], ["[[Null Cartel]]", "[[Free Coil Union]]"], [
         "faction.null_cartel", "faction.free_coil_union"], "Red ledgers, chain abaci, armed clerks, stamped mercy.", "Some foundational debts are forged, but the city depends on them being believed.", "ready", True, True),
        ("Municipal Enclosure", "faction.municipal_enclosure", "major", "Toll Gate 17-Black", "location.toll_gate_17_black", "Marshal Drem", "npc.marshal_drem", ["order", "permits", "managed movement"], ["[[Chain Choir]]", "[[Gravewater Kin]]"], [
         "faction.chain_choir", "faction.gravewater_kin"], "Permit seals, shock mauls, bad lamps, numbered gates.", "A bribery ledger could topple three checkpoint captains if it surfaced intact.", "ready", True, True),
        ("Spire Regents", "faction.spire_regents", "major", "Regent Lift Terminus", "location.regent_lift_terminus", "Regent Sol", "npc.regent_sol", ["altitude", "lineage", "clean air"], ["[[Velvet Circuit]]", "[[Free Coil Union]]"], [
         "faction.velvet_circuit", "faction.free_coil_union"], "White tiles, altitude seals, quiet guards, perfumed air.", "Several regent houses are functionally bankrupt but hiding behind ceremonial access rights.", "ready", True, True),
        ("Free Coil Union", "faction.free_coil_union", "major", "Union Boltroom", "location.union_boltroom", "Coil Mother Jan", "npc.coil_mother_jan", ["worker survival", "repair truth", "shared leverage"], ["[[Helix Furnace Combine]]", "[[Ledger Guild]]"], [
         "faction.helix_furnace_combine", "faction.ledger_guild"], "Copper coil pins, shared masks, strike maps, welded doors.", "They have proof Helix falsified pressure data before three worker deaths.", "ready", True, True),
        ("Gravewater Kin", "faction.gravewater_kin", "minor", "Gravewater Lock", "location.gravewater_lock", "Nessa Gravetide", "npc.nessa_gravetide", ["kinship", "sump routes", "the useful dead"], ["[[Municipal Enclosure]]", "[[Chrome Sepulcher]]"], [
         "faction.municipal_enclosure", "faction.chrome_sepulcher"], "Fog lamps, bone charms, black boats, hook poles.", "They know which bodies were delivered to the sump before their official death dates.", "ready", True, True),
        ("Bone Dust Reclaimers", "faction.bone_dust_reclaimers", "minor", "Ash Sieve Yard", "location.ash_sieve_yard", "Toma Bone-Dust", "npc.toma_bone_dust", ["salvage", "ash rights", "proof by residue"], [
         "[[Helix Furnace Combine]]"], ["faction.helix_furnace_combine"], "Gray tarps, bone sieves, ash masks, stamped scrap tags.", "Their best salvage is documentary evidence, not metal.", "draft", False, False),
        ("Helix Ascendants", "faction.helix_ascendants", "minor", "Furnace Nine", "location.furnace_nine", "Ilyra Helix-White", "npc.ilyra_helix_white", ["succession", "purity", "managed disaster"], ["[[Helix Furnace Combine]]", "[[Free Coil Union]]"], [
         "faction.helix_furnace_combine", "faction.free_coil_union"], "White furnace seals, private inspectors, ceremonial respirators.", "They want a controlled catastrophe to justify replacing the current Combine leadership.", "draft", False, False),
    ]

    notes: list[NoteSpec] = []
    for (
        name,
        object_id,
        faction_type,
        base_location,
        base_location_id,
        leader,
        leader_id,
        values,
        conflicts,
        conflict_ids,
        signature,
        hidden_info,
        status,
        known,
        voyage,
    ) in rows:
        notes.append(
            NoteSpec(
                f"03_Factions/{name}.md",
                _meta(
                    object_id,
                    "faction",
                    name,
                    status=status,
                    known=known,
                    voyage=voyage,
                    tags=[f"faction/{faction_type}"],
                )
                | {
                    "factionType": faction_type,
                    "baseLocation": f"[[{base_location}]]",
                    "baseLocationId": base_location_id,
                    "leader": f"[[{leader}]]",
                    "leaderId": leader_id,
                    "values": values,
                    "conflicts": conflicts,
                    "conflictIds": conflict_ids,
                    "signature": signature,
                    "hiddenInfo": hidden_info,
                },
                _clean(
                    f"""
                    # {name}

                    {name} operates from [[{base_location}]] and is represented most often by [[{leader}]].

                    ## Public Face

                    They claim their methods are necessary because Vantarum Hive punishes anyone who acts too slowly.

                    ## Values

                    {_bullets(values, indent="                    ")}

                    ## Methods

                    Pressure first. Contracts second. Public examples when the city needs a lesson.

                    ## Hidden Info

                    > [!secret]
                    > {hidden_info}
                    """
                ),
            )
        )
    return notes


def _traits() -> list[NoteSpec]:
    rows = [
        ("Furnace-Born", "industrial background", ["attribute.toughness"], [
         "Once per session, reduce a heat or stamina complication tied to furnace conditions."]),
        ("Redmarket Ear", "social background", ["skill.savvy_trader"], [
         "Ask one extra question when reading a market, broker, or price."]),
        ("Sump-Survivor", "hazard background", ["skill.chem_resilience"], [
         "Ignore the first minor bad-air complication in a sump or drainage scene."]),
        ("Debt-Marked", "social burden", [],
         ["Start with one useful contact and one creditor who can appear as a complication."]),
    ]

    return [
        NoteSpec(
            f"05_Player/Traits/{name}.md",
            _meta(f"trait.{_slug(name)}", "trait", name)
            | {"category": category, "requirements": requirements, "effects": effects},
            _clean(
                f"""
                # {name}

                ## Effects

                {_bullets(effects)}
                """
            ),
        )
        for name, category, requirements, effects in rows
    ]


def _items() -> list[NoteSpec]:
    rows = [
        ("Breath Mask", "gear", 2, "common", [
         "Reduce one bad-air complication when filters are fresh."]),
        ("Shock Maul", "weapon", 4, "restricted", [
         "Threatens stamina or wounds depending on force and armor."]),
        ("Punch-Card Relay Key", "tool", 3, "uncommon",
         ["Bypass one old municipal relay when the matching booth hardware exists."]),
    ]

    return [
        NoteSpec(
            f"05_Player/Items/{name}.md",
            _meta(f"item.{_slug(name)}", "item", name)
            | {"itemType": item_type, "cost": cost, "rarity": rarity, "effects": effects},
            _clean(
                f"""
                # {name}

                ## Effects

                {_bullets(effects)}
                """
            ),
        )
        for name, item_type, cost, rarity, effects in rows
    ]


def _campaign_notes() -> list[NoteSpec]:
    return [
        NoteSpec(
            "06_Campaigns/Active Campaign/Campaign State.md",
            _meta(
                "campaign.active_campaign",
                "campaign",
                "Active Campaign",
                voyage=False,
                tags=["campaign/active"],
            )
            | {
                "currentRegion": "[[Redmarket]]",
                "currentRegionId": "region.redmarket",
                "activeFactionIds": [
                    "faction.ledger_guild",
                    "faction.municipal_enclosure",
                    "faction.helix_furnace_combine",
                ],
                "clocks": {
                    "heat": {"current": 0, "max": 6},
                    "bad_air": {"current": 1, "max": 6},
                    "debt": {"current": 2, "max": 6},
                },
            },
            _clean(
                """
                # Active Campaign

                This note is the campaign control panel for current pressure, discovered secrets, active factions, and session continuity.

                ## Current Focus

                The default starting pressure is [[Redmarket]], where the [[Ledger Guild]] and [[Municipal Enclosure]] turn papers into leverage.

                ## Discovered Secrets

                Add discovered stable IDs here during play. Do not reveal hidden information in player-facing notes until it appears in the campaign state.
                """
            ),
        )
    ]


def _indexes() -> list[NoteSpec]:
    return [
        NoteSpec(
            "07_Indexes/Faction Index.md",
            _meta("index.factions", "index", "Faction Index",
                  voyage=False, bespoke=False),
            _clean(
                """\
                # Faction Index

                ```dataview
                TABLE factionType, baseLocation, leader, status
                FROM "03_Factions"
                WHERE type = "faction"
                SORT factionType ASC, name ASC
                ```
                """
            ),
        ),
        NoteSpec(
            "07_Indexes/Location Index.md",
            _meta("index.locations", "index", "Location Index",
                  voyage=False, bespoke=False),
            _clean(
                """\
                # Location Index

                ```dataview
                TABLE region, factions, known, status
                FROM "02_World/Locations"
                WHERE type = "location"
                SORT region ASC, name ASC
                ```
                """
            ),
        ),
        NoteSpec(
            "07_Indexes/Hidden Info Index.md",
            _meta(
                "index.hidden_info",
                "index",
                "Hidden Info Index",
                known=False,
                voyage=False,
                bespoke=False,
                tags=["gm/secret"],
            ),
            _clean(
                """\
                # Hidden Info Index

                ```dataview
                TABLE type, hiddenInfo
                FROM "02_World" OR "03_Factions" OR "04_Characters/NPCs"
                WHERE hiddenInfo != ""
                SORT type ASC, name ASC
                ```
                """
            ),
        ),
        NoteSpec(
            "07_Indexes/Rules Index.md",
            _meta("index.rules", "index", "Rules Index",
                  voyage=False, bespoke=False),
            _clean(
                """\
                # Rules Index

                ```dataview
                TABLE type, attribute, skillType, status
                FROM "01_Rules"
                WHERE contains(["resource", "attribute", "skill", "ability", "trigger"], type)
                SORT type ASC, name ASC
                ```
                """
            ),
        ),
        NoteSpec(
            "07_Indexes/Region Index.md",
            _meta("index.regions", "index", "Region Index",
                  voyage=False, bespoke=False),
            _clean(
                """\
                # Region Index

                ```dataview
                TABLE x, y, realm, factions, status
                FROM "02_World/Regions"
                WHERE type = "region"
                SORT y DESC, x ASC
                ```
                """
            ),
        ),
    ]


def _template_files() -> list[RawFileSpec]:
    return [
        RawFileSpec(
            "08_Templates/Template - Faction.md",
            """
            ---
            id: faction.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
            type: faction
            name: "<% tp.file.title %>"
            status: draft
            known: false
            factionType: minor
            baseLocation: ""
            baseLocationId: ""
            leader: ""
            leaderId: ""
            values: []
            conflicts: []
            conflictIds: []
            signature: ""
            hiddenInfo: ""
            export:
              voyage: true
              bespoke: true
            tags:
              - vantarum/faction
            ---

            # <% tp.file.title %>

            ## Public Face

            ## Wants

            ## Methods

            ## Hidden Info

            > [!secret]
            >
            """,
        ),
        RawFileSpec(
            "08_Templates/Template - Location.md",
            """
            ---
            id: location.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
            type: location
            name: "<% tp.file.title %>"
            status: draft
            known: false
            basicInfo: ""
            x: 0
            y: 0
            radius: 10
            region: ""
            regionId: ""
            complexityType: complex
            detailType: detailed
            areas: {}
            factions: []
            factionIds: []
            visualTags: []
            hiddenInfo: ""
            export:
              voyage: true
              bespoke: true
            tags:
              - vantarum/location
            ---

            # <% tp.file.title %>

            ## Description

            ## Scene Pressures
            -

            ## Hidden Info
            > [!secret]
            >
            """,
        ),
        RawFileSpec(
            "08_Templates/Template - Skill.md",
            """
            ---
            id: skill.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
            type: skill
            name: "<% tp.file.title %>"
            status: draft
            known: true
            skillType: utility
            attribute: ""
            attributeId: ""
            startingItems: []
            export:
              voyage: true
              bespoke: true
            tags:
              - vantarum/skill
            ---

            # <% tp.file.title %>

            ## Use When
            -

            ## Failure Complications
            -
            """,
        ),
        RawFileSpec(
            "08_Templates/Template - NPC.md",
            """
            ---
            id: npc.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
            type: npc
            name: "<% tp.file.title %>"
            status: draft
            known: false
            role: ""
            faction: ""
            factionId: ""
            location: ""
            locationId: ""
            hiddenInfo: ""
            export:
              voyage: true
              bespoke: true
            tags:
              - vantarum/npc
            ---

            # <% tp.file.title %>

            ## At The Table

            ## Hidden Info
            > [!secret]
            >
            """,
        ),
        RawFileSpec(
            "08_Templates/Template - Campaign State.md",
            """
            ---
            id: campaign.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
            type: campaign
            name: "<% tp.file.title %>"
            status: draft
            known: true
            currentRegion: ""
            currentRegionId: ""
            activeFactionIds: []
            clocks: {}
            export:
              voyage: false
              bespoke: true
            tags:
              - vantarum/campaign
            ---

            # <% tp.file.title %>

            ## Current Focus
            ## Discovered Secrets
            """,
        ),
        RawFileSpec(
            "08_Templates/Template - Session.md",
            """
            ---
            id: session.<% tp.date.now("YYYYMMDD") %>
            type: session
            name: "Session <% tp.date.now("YYYY-MM-DD") %>"
            status: draft
            known: true
            campaign: "[[Campaign State]]"
            campaignId: campaign.active_campaign
            sessionNumber: 0
            date: "<% tp.date.now("YYYY-MM-DD") %>"
            discoveredIds: []
            export:
              voyage: false
              bespoke: true
            tags:
              - vantarum/session
            ---

            # Session <% tp.date.now("YYYY-MM-DD") %>

            ## Recap
            ## Active Pressures
            ## Discoveries
            ## GM Notes
            """,
        ),
    ]


def _slug(value: str) -> str:
    return (
        value.strip()
        .lower()
        .replace("&", "and")
        .replace("/", "_")
        .replace("-", "_")
        .replace(" ", "_")
    )
