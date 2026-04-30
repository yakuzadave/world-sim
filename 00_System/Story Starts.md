---
id: system.story_starts
type: config
name: Story Starts
status: ready
known: true
settingsSection: storyStarts
settings:
  Random:
    name: Random
    description: >-
      Begin somewhere in Vantarum Hive where hunger, debt, territory, or opportunity has teeth.
    storyStart: >-
      Generate a story start appropriate to the player's chosen traits. Draw on Vantarum Hive lore to create a concrete situation in a specific location. Include a practical pressure, a visible NPC, and at least one route besides fighting. Do not force a predetermined destiny.
    locations: []
    locationAreas: []
    isDefault: true
  Toll Trouble:
    name: Toll Trouble
    description: >-
      A checkpoint dispute turns ugly at the edge of Redmarket.
    storyStart: >-
      Begin at Toll Gate 17-Black in Redmarket. The player is stuck in a crowd while an Enclosure officer blocks passage over a disputed toll, a crying courier clutches a sealed package, and gang lookouts watch from a tea stall roof. The pressure is immediate but not yet violent.
    locations:
      - Toll Gate 17-Black
    locationAreas:
      - Redmarket
    isDefault: false
  Bad Air Shift:
    name: Bad Air Shift
    description: >-
      A filter engine fails during a work cycle, and someone is hiding the cause.
    storyStart: >-
      Begin near The Brass Lung in Furnace Nine. Sirens cut through the heat as workers seal cloth over their mouths. A foreman orders everyone back to work, while a Free Coil contact whispers that the failure was no accident.
    locations:
      - The Brass Lung
    locationAreas:
      - Furnace Nine
    isDefault: false
  Sump Ferry Debt:
    name: Sump Ferry Debt
    description: >-
      A lantern ferry offers passage below the floodline, but the price is not only scrip.
    storyStart: >-
      Begin on the Mournlight Ferry in the Black Sump. Chemical water knocks against the hull. The ferryman knows the player's name and asks for a favor before he will cross. Something large moves under the black water.
    locations:
      - Mournlight Ferry
    locationAreas:
      - Black Sump
    isDefault: false
  The Broke Saint Job:
    name: The Broke Saint Job
    description: >-
      A job offer arrives in a cantina where every table is listening.
    storyStart: >-
      Begin inside The Broke Saint Cantina. A singer cuts her song short as a wounded broker drops a brass guild seal onto the player's table and says, 'I need someone stupid, brave, or hungry.' Several people hear him.
    locations:
      - The Broke Saint Cantina
    locationAreas:
      - Redmarket
    isDefault: false
  Ashline Run:
    name: Ashline Run
    description: >-
      A convoy beacon calls from outside the hive wall.
    storyStart: >-
      Begin at Pale Road Beacon on the Ash Verge. The storm is low and gray. A broken convoy signal repeats three words over the vox: 'alive, trapped, paid.' A rival crew arrives at the same time.
    locations:
      - Pale Road Beacon
    locationAreas:
      - Ash Verge
    isDefault: false
  White Mask Error:
    name: White Mask Error
    description: >-
      A forbidden machine archive wakes and names the player as authorized.
    storyStart: >-
      Begin in the Wireways outside the White Mask Annex. A sealed door opens when the player approaches. Inside, cold lights switch on one by one, and a machine voice says the player's name wrong.
    locations:
      - White Mask Annex
    locationAreas:
      - The Wireways
    isDefault: false
  Cinderlift Drop:
    name: Cinderlift Drop
    description: >-
      A sabotaged freight lift starts moving with the wrong cargo and too many witnesses.
    storyStart: >-
      Begin on Cinderlift 9 in Furnace Nine. The lift doors grind shut around workers, chained cargo, and Brakk Helix-Low. The emergency brake warning blinks red, someone whispers that Free Coil did it, and the lift begins descending toward sealed levels it is not scheduled to visit.
    locations:
      - Cinderlift 9
    locationAreas:
      - Furnace Nine
    isDefault: false
  Clinic Bill Comes Due:
    name: Clinic Bill Comes Due
    description: >-
      A black clinic calls in a medical debt during a crowded market night.
    storyStart: >-
      Begin outside Dross Saint Clinic in Redmarket. Vexa Morrowglass sends a masked orderly to find the player with a stamped clinic debt tag. The debt can be paid with scrip, a favor, or the sealed evidence packet currently being carried by someone who does not know its worth.
    locations:
      - Dross Saint Clinic
      - The Broke Saint Cantina
    locationAreas:
      - Redmarket
    isDefault: false
  Moth Canal Quarantine:
    name: Moth Canal Quarantine
    description: >-
      A sump canal is sealed while kin, smugglers, and officers argue over who counts as contaminated.
    storyStart: >-
      Begin on Moth Canal in the Black Sump. Enclosure lanterns sweep the water. Mire-Anka's boat is trapped between a quarantine chain and a Cartel skiff full of nervous cargo. Pale moths gather under the bridge where no body is visible yet.
    locations:
      - Moth Canal
      - Mournlight Ferry
    locationAreas:
      - Black Sump
    isDefault: false
  The Breath Ledger:
    name: The Breath Ledger
    description: >-
      An auditor asks for help proving that an air shutoff was murder by paperwork.
    storyStart: >-
      Begin in the public waiting room of the Ledger Hall of Breath. The vent coughs warm dust. Auditor Sella Vane slides a number ticket into the player's hand and murmurs that seven hours of air were not lost by mistake. A notary with a shock baton watches the benches.
    locations:
      - Ledger Hall of Breath
    locationAreas:
      - Crownsmoke Spire
    isDefault: false
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/settings
---

# Story Starts

Canonical reconstruction of the real Voyage `storyStarts` section.