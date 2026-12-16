# BrawlStarsOntology

## Naming 

### All individuals and classes names follow `PascalCase` (`UpperCamelCase`) convention.
### All properties and variable names follow `lowerCamelCase` convention.

## Prefixes:
* bs: = http://fmfi.uniba.sk/brawlstars# (our classes, properties, and individuals)
* rdfs: = built-in RDF labels (rdfs:label = Name, rdfs:comment = Description)
* xsd: = data types (xsd:string, xsd:integer, xsd:float)

# Brawler

## bs:Brawler
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasBrawlerClass : bs:BrawlerClass (functional)
* bs:hasRarity : bs:BrawlerRarity (functional)
* bs:health : xsd:integer (functional)
* bs:movementSpeed : xsd:string (functional, official Brawl Stars naming)
* bs:hasAbility : bs:Ability

## bs:BrawlerRarity (individuals)
1) bs:StartingBrawler
2) bs:Rare
3) bs:SuperRare
4) bs:Epic
5) bs:Mythic
6) bs:Legendary
7) bs:Ultra

## bs:BrawlerClass (individuals)
1) bs:Tank
2) bs:Assassin
3) bs:Support
4) bs:Controller
5) bs:DamageDealer
6) bs:Marksman
7) bs:Artillery

## bs:Effect
* bs:effectAmount : xsd:integer (functional)
* bs:effectPercentage : xsd:float (functional, decimal)
* bs:effectDuration : xsd:float (functional, in seconds)

Subclasses:
1) bs:DamageEffect
2) bs:HealingEffect
3) bs:ControlEffect
4) bs:BuffEffect
5) bs:DebuffEffect
6) bs:UtilityEffect
7) bs:MovementEffect

Subsubclasses:
1) bs:StunEffect rdfs:subClassOf bs:ControlEffect 
2) bs:SlowEffect rdfs:subClassOf bs:ControlEffect
3) bs:KnockbackEffect rdfs:subClassOf bs:ControlEffect 
4) bs:HealingReductionEffect rdfs:subClassOf bs:DebuffEffect 
5) bs:LifestealEffect rdfs:subClassOf bs:HealingEffect 
6) bs:ShieldEffect rdfs:subClassOf bs:BuffEffect 
7) bs:SuperLoadEffect rdfs:subClassOf bs:BuffEffect `# For example Buzz's circle `
8) bs:AccelerateEffect rdfs:subClassOf bs:MovementEffect
9) bs:WallBreakEffect rdfs:subClassOf bs:UtilityEffect 
10) bs:WaterWalkEffect rdfs:subClassOf bs:MovementEffect
11) bs:ObstaclePassingEffect rdfs:subClassOf bs:MovementEffect `# For example Shade's super`
12) bs:LungeEffect rdfs:subClassOf bs:MovementEffect

## bs:Ability
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasEffect : bs:Effect

Subclasses:
1) bs:Attack
2) bs:Super
3) bs:Gadget
4) bs:StarPower
5) bs:Hypercharge
6) bs:Buffie
7) bs:Gear
8) bs:SpecialAbility

### bs:Attack (subclass of bs:Ability)
* bs:range : xsd:string (functional, official Brawl Stars naming)
* bs:reloadSpeed : xsd:string (functional, official Brawl Stars naming)

### bs:Super (subclass of bs:Ability)
* bs:range : xsd:string (functional, official Brawl Stars naming)

### bs:Gadget (subclass of bs:Ability)
* bs:cooldown : xsd:integer (functional, in seconds)

### bs:StarPower (subclass of bs:Ability)

### bs:Hypercharge (subclass of bs:Ability)

### bs:Buffie (subclass of bs:Ability)

Subclasses:
1) bs:GadgetBuffie
2) bs:StarBuffie
3) bs:HyperBuffie

#### bs:GadgetBuffie (subclass of bs:Buffie)

#### bs:StarBuffie (subclass of bs:Buffie)

#### bs:HyperBuffie (subclass of bs:Buffie)

### bs:Gear (subclass of bs:Ability)

Subclasses:
1) bs:SuperRareGear
2) bs:EpicGear
3) bs:MythicGear

#### bs:SuperRareGear (subclass of bs:Gear)

#### bs:EpicGear (subclass of bs:Gear)

#### bs:MythicGear (subclass of bs:Gear)

### bs:SpecialAbility (subclass of bs:Ability)

# GameModes

## bs:GameMode
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasObjective : bs:Objective
* bs:hasGameModeFamily : bs:GameModeFamily (functional)
* bs:teamSize : xsd:integer (functional)
* bs:numberOfTeams : xsd:integer (functional)

## bs:GameModeFamily (individuals)
1) bs:ShowdownMode
2) bs:GemGrabMode
3) bs:BrawlBallMode
4) bs:HeistMode
5) bs:KnockoutMode
6) bs:BrawlHockeyMode
7) bs:DuelsMode
8) bs:BasketBrawlMode
9) bs:BrawlArenaMode
10) bs:HotZoneMode

## bs:EventGameModeFamily (subclass of bs:GameModeFamily, individuals)
1) bs:RoboRumbleMode
2) bs:BossFightMode

## bs:Objective (individuals)
1) bs:GemCollection
2) bs:GoalScoring
3) bs:Elimination
4) bs:Occupation
5) bs:BaseDestruction
6) bs:BaseDefense
7) bs:BossDefeat
