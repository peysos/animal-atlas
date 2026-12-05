# 20 Questions: words and names the game understands

Generated from the game itself (`twenty-questions.html` and `twenty-questions-data.js`) on 2026-12-02. Rerun after changes: the list below is built from the same rules the game uses.

## How a question is read

1. Capital letters, `?` and `!` are ignored.
2. These sentence starters are removed: **is / was / are / does / did / can / could / would / will** followed by **it / this / that / the animal / this animal / your animal / the genus / they / its**. Example: "Is it a cat?" becomes "a cat".
3. These little words at the front are removed (repeatedly): a, an, the, some, kind of, type of, sort of, part of, in, inside, within, from, (a) member of, related to, considered, classified as, belong(s/ing) to, under, one of, of, any, (an) example of. Example: "in the cat family" becomes "cat family".
4. A rank word at the end is removed: family, order, class, group, clade, genus, phylum, superorder, suborder, infraclass, subfamily, tribe. "cat family" becomes "cat".
5. Plurals are turned into singulars, so "cats", "octopuses", "geese" and "wolves" work like "cat", "octopus", "goose" and "wolf".
6. **Spelling help:** if a word is close to a name the game knows (1 to 3 letters off, depending on length), it shows a **Did you mean ...?** button that asks again with the right spelling. A misspelled guess that matches no genus also gets a suggestion and does not use a question.
7. If nothing is left that the game recognises, it says it can't answer and **does not use a question**.

## Extinct or alive

| Words in the question | Answer is about |
|---|---|
| extinct, died out, dead, prehistoric, gone extinct, fossil only | Yes if it is extinct |
| alive, living, extant, still around, exist(s) today, around today, still exist | Yes if it is alive today |
| ...with "not", "n't" or "no longer" | the opposite |

## Body questions

These work in a question that also has **have / has / got / with** (e.g. "Does it have fur?").

| Words | Means it is in |
|---|---|
| fur, hair, furry, hairy, milk, nurse | Mammalia (mammals) |
| feather(s) | Avialae (birds and their closest kin) |
| backbone, spine, vertebrae, skeleton inside | Vertebrata (animals with a backbone) |
| eight legs / 8 legs | Arachnida (arachnids) |
| six legs / 6 legs | Insecta (insects) |
| pouch | Marsupialia (marsupials) |
| tentacle(s) | Cephalopoda (octopuses, squid and kin) |

## Trait questions (habitat, flight, diet, legs, beak, size, time)

Every genus has a line in `tools/traits-*.txt` with its habitat, flight, diet, legs, beak, rough weight, the time it lived, venom and eggs. These questions are answered from that line. They only work once the secret is a genus (they always are). Sizes and dates are rough estimates. Gold answers mean **Partly**, **About the same** or **Unknown**.

| Ask about | Example words | Answer |
|---|---|---|
| Water or land | aquatic, marine, lives in water, swims; land animal, terrestrial, lives on land; semi-aquatic, amphibious, water and land | Yes / No; semi-aquatic animals get **Partly** for aquatic or land questions |
| Flying | can it fly, can it glide, is it a flyer / glider | gliders (flying squirrels, Draco...) are **No** for fly and **Yes** for glide |
| Diet | carnivore, meat eater, predator, hunts, eats fish; herbivore, plant eater; omnivore; insectivore, eats insects; filter feeder; parasite, drinks blood; scavenger, detritivore | Yes if that is its main diet. "carnivore" means the diet; ask "carnivoran" for the group Carnivora |
| Legs | legless / no legs, two legs, biped, four legs, quadruped, six legs, eight legs, many legs, any number, has legs | counts the legs or limbs it walks on (flippers and fins count as none) |
| Beak | beak, bill | Yes / No |
| Size | bigger / larger / heavier / taller / smaller / lighter than a person, child, baby, car, bus, truck, house, horse, cow, or any animal on the chart ("bigger than a mouse") | compares rough weights; within 15% is **About the same**; groups use the middle weight of their genera |
| Time | Precambrian, Ediacaran, Cambrian, Ordovician, Silurian, Devonian, Carboniferous, Permian, Triassic, Jurassic, Cretaceous, Paleocene, Eocene, Oligocene, Miocene, Pliocene, Pleistocene / ice age, Holocene, Paleogene, Neogene, Quaternary, Paleozoic, Mesozoic / age of dinosaurs, Cenozoic | Yes if the time it lived overlaps that period ("was it alive during the Cambrian?") |
| Venom | venom, venomous, sting, stinger | Yes / No |
| Eggs | lays eggs, hatches from an egg; live birth, gives birth, born alive | Yes / No, or **Unknown** for animals where nobody knows |

A question that is really a name (for example "short-beaked echidna" or "parrot-beaked dinosaur") is answered as a name, not as a trait.

## Special words

These have their own meaning instead of one group on the chart.

| Word | Yes when |
|---|---|
| fish | it has a backbone but is not a four-limbed tetrapod (sharks, ray-finned fish, lobe-finned fish, lampreys, hagfish) |
| reptile | it is in Reptilia but is not a bird (non-bird dinosaurs count; birds get a note) |
| invertebrate | it is an animal without a backbone |
| animal | it is in Animalia |
| dinosaur | it is in Dinosauria (birds count, with a "birds are living dinosaurs" note) |
| bird of prey | it is in Accipitriformes, Falconiformes, Strigiformes or Cathartiformes (hawks, eagles, falcons, owls, New World vultures) |
| monkey | it is in Cercopithecidae, Atelidae or Cebidae (Old World and New World monkeys; apes do not count) |
| ungulate / hoofed mammal / hoofed animal | it is an odd-toed ungulate (Perissodactyla) or an even-toed ungulate (Cetartiodactyla except whales), or in the extinct hoofed groups Litopterna, Notoungulata, Dinocerata or Mesonychia |
| odd-toed ungulate | it is in Perissodactyla (horses, rhinos, tapirs) |
| even-toed ungulate | it is in Cetartiodactyla but is not a whale (deer, cattle, pigs, camels, giraffes, hippos) |

## Shortcut words

These everyday words go straight to one group.

| Word | Group |
|---|---|
| amphibian | Amphibia |
| ape | Hominoidea |
| arachnid | Arachnida |
| arthropod | Arthropoda |
| bat | Chiroptera |
| bear | Ursidae |
| beetle | Coleoptera |
| bird | Aves |
| bug | Insecta |
| butterfly | Lepidoptera |
| carnivoran | Carnivora |
| cat | Felidae |
| cephalopod | Cephalopoda |
| cetacean | Cetacea |
| cnidarian | Cnidaria |
| cobra | Naja |
| coral | Anthozoa |
| crocodilian | Crocodylia |
| crustacean | Crustacea |
| dog | Canidae |
| dolphin | Delphinidae |
| echinoderm | Echinodermata |
| frog | Anura |
| insect | Insecta |
| jellyfish | Cnidaria |
| lizard | Lacertilia |
| mammal | Mammalia |
| marsupial | Marsupialia |
| mollusc | Mollusca |
| mollusk | Mollusca |
| moth | Lepidoptera |
| newt | Caudata |
| orangutan | Pongo |
| primate | Primates |
| pterosaur | Pterosauria |
| ray | Batoidea |
| rodent | Rodentia |
| salamander | Caudata |
| shark | Selachii |
| snake | Serpentes |
| spider | Araneae |
| sponge | Porifera |
| turtle | Testudines |
| vertebrate | Vertebrata |
| whale | Cetacea |

## Words the game refuses (too vague)

These cover several unrelated groups or a behaviour, so the game says it can't answer and **does not use a question**:

worm, fly, flyer, flying, pet, monster, big, small, huge, tiny, creature, bug eater.

## How names are matched

Every entry on the chart answers to its **scientific name** and to the names below. When a name fits several entries, the game uses the most specific ones: a bigger group is ignored if a smaller entry inside it matches at least as well. If no name below matches, it tries a looser match on the search words (all the words must appear), and if that fails too, it can't answer.

**English forms of scientific names** also work for every entry: chordate = Chordata, vertebrate = Vertebrata, arthropod = Arthropoda, mammal = Mammalia, amphibian = Amphibia, felid = Felidae, hominid = Hominidae, primate = Primates, panther = Panthera, and so on.

Strength of each name: **whole description** (the box's subtitle, e.g. "octopuses") is strongest, then **hand-listed common names** (from `tools/common-names.json`), then **one item of a list** (e.g. "nautilus" in "octopuses, squid & nautilus").

Names are shown in their singular form; plurals work too.

## Genera you can guess (555)

Guessing any of these names wins when that genus is the secret. "Is it a [name]?" works the same way. A dagger (†) marks extinct genera.

| Genus | Accepted names besides the scientific name |
|---|---|
| † Acanthostega | eight-fingered tetrapod |
| Acinonyx | cheetah |
| Acipenser | atlantic sturgeon, lake, lake sturgeon |
| Acropora | staghorn coral |
| Actinia | beadlet anemone |
| Aedes | mosquito, yellow fever mosquitoe |
| † Aenocyon | dire wolf |
| † Aepyornis | elephant bird, giant elephant bird |
| Agalychnis | red-eyed leaf frog |
| Ailuropoda | giant panda, panda, panda bear |
| Alcedo | common kingfisher, kingfisher |
| Alces | elk, moose |
| Aliger | milk conch, queen, queen conch |
| Alligator | american, american alligator, chinese alligator, gator |
| † Allosaurus | jurassic predator |
| Alouatta | howler monkey |
| † Amargasaurus | neck-spined sauropod |
| † Ambulocetus | walking whale |
| Ambystoma | axolotl, tiger salamander |
| Amia | bowfin |
| † Amphicyon | bear dog, beardog, giant bear dog |
| Amphiuma | amphiuma - eel-like salamander, eel-like salamander |
| Anas | duck, mallard |
| † Andrewsarchus | giant-skulled predator |
| Andrias | asian giant salamander |
| Anguilla | american eel, european, european eel |
| Anguis | slow worm |
| † Ankylosaurus | armored tank dinosaur |
| † Anomalocaris | cambrian apex predator |
| Anopheles | malaria mosquito, malaria mosquitoe, mosquito |
| Antedon | rosy feather star |
| † Anurognathus | small insect-eating pterosaur |
| Apalone | american softshell |
| Aphis | bean, bean aphid, cotton aphid |
| Apis | bee, honey bee, honeybee |
| Aptenodytes | emperor, emperor penguin, king penguin, penguin |
| Apus | common swift |
| Aquila | eagle, golden eagle |
| Ara | macaw, parrot, scarlet macaw |
| † Arandaspis | arandaspid, early armored jawless fish |
| Arapaima | arapaima - pirarucu, pirarucu |
| † Archaeoindris | gorilla-sized lemur |
| † Archaeopteryx | early bird |
| † Archelon | largest sea turtle |
| Archilochus | hummingbird, ruby-throated hummingbird |
| Arctocebus | calabar angwantibo, golden, golden angwantibo |
| † Arctodus | short-faced bear |
| Ardea | great heron |
| † Argentavis | giant teratorn |
| Arion | roundback slug |
| Armadillidium | common pill woodlice |
| † Arsinoitherium | twin-horned giant |
| Artemia | brine shrimp, brine shrimp - sea monkey, sea monkey |
| † Arthropleura | giant millipede |
| Ascidia | solitary sea squirt |
| Asterias | common starfish, sea star, starfish |
| Astyanax | blind cavefish, mexican tetra |
| Ateles | spider monkey |
| Atractosteus | alligator gar |
| Atta | ant, leafcutter ant |
| † Australopithecus | upright ape such as lucy |
| † Baculites | straight-shelled ammonite |
| Balaena | bowhead whale |
| Balaenoptera | blue, blue whale, fin whale, minke whale |
| Balanus | common acorn barnacle |
| † Baryonyx | heavy-clawed fish-eater |
| † Basilosaurus | long-bodied early whale |
| Bathynomus | giant deep-sea isopod |
| Boa | boa constrictor |
| Bombus | bee, bumble bee, bumblebee |
| † Borealopelta | armored plant-eater |
| Bos | bison, bull, cattle, cow, ox, yak |
| † Brachiosaurus | towering long-neck |
| Brachypelma | mexican red-knee tarantula, red-knee tarantula, tarantula |
| Branchiostoma | common lancelet |
| Branta | canada goose, goose |
| † Brazilosaurus | brazilian mesosaur |
| Brookesia | leaf chameleon |
| † Broomistega | small burrowing amphibian |
| Bubo | eagle owl, great horned owl, owl, snowy owl |
| Buceros | great hornbill |
| Bufo | common toad, toad |
| Cacatua | cockatoo, white cockatoo |
| Caecilia | south american caecilian |
| Caiman | spectacled caiman |
| Calanus | calanoid copepod |
| Callinectes | blue crab, crab |
| Callithrix | common marmoset |
| Callorhinchus | elephant fish, elephant fish - plownose chimaera, plownose chimaera |
| Camelus | bactrian camel, camel, dromedary, dromedary camel |
| Canis | coyote, dingo, dog, domestic dog, gray wolf, grey wolf, jackal, wolf |
| Capra | goat, ibex |
| Caprimulgus | typical nightjar |
| Carabus | large ground beetle |
| Caracal | african golden cat |
| Carassius | goldfish |
| Carcharhinus | blacktip shark, bull, bull shark |
| Carcharodon | great white, great white shark, white shark |
| Cardinalis | northern cardinal |
| Caretta | loggerhead sea turtle |
| Cariama | red-legged seriema |
| † Carnotaurus | horned theropod |
| Castor | american, american beaver, beaver, eurasian beaver |
| † Castoroides | bear-sized giant beaver |
| Casuarius | cassowary, cassowary specy |
| Cathartes | buzzard, turkey vulture, vulture |
| Cavia | cavy, guinea pig |
| Cebus | capuchin monkey |
| Cephalopterus | umbrellabird |
| Ceratotherium | rhino, white rhino |
| Cervus | deer, elk, red deer, wapiti |
| † Chaeropus | pig-footed bandicoot |
| Chamaeleo | chameleon, true chameleon |
| † Charnia | ediacaran frond |
| Chelifer | book scorpion |
| Chelonia | green sea turtle, sea turtle |
| Chelonoidis | galapago tortoise, giant tortoise, tortoise |
| Chelydra | common snapping turtle |
| Chimaera | shortnose chimaera |
| Chinchilla | (scientific name only) |
| Chironex | sea wasp |
| Chrysochloris | cape golden mole |
| Chrysoperla | green lacewing |
| Ciconia | black stork, white, white stork |
| Clupea | atlantic, pacific herring |
| † Coelodonta | woolly rhino, woolly rhinoceros |
| Colius | speckled, speckled mousebird, white-backed mousebird |
| Coluber | north american racer |
| Columba | dove, pigeon, rock dove, rock pigeon |
| † Confuciusornis | early beaked bird |
| Cordylus | girdled lizard |
| Correlophus | crested gecko |
| Corvus | crow, raven, true crow |
| Crassostrea | cupped oyster |
| Crocodylus | croc, crocodile, nile crocodile, saltwater crocodile, true crocodile |
| Crocuta | hyena, spotted hyena |
| Crotalus | rattlesnake |
| Cryptobranchus | hellbender |
| Cryptochiton | giant pacific chiton |
| Cryptoprocta | fossa, relative |
| Ctenocephalides | cat, cat flea, dog flea |
| Cuculus | common cuckoo |
| Cyanocitta | blue, blue jay, steller's jay |
| Cymothoa | tongue-eating louse |
| Cynomys | prairie dog |
| Cynops | fire-bellied newt |
| Cyprinus | carp, common carp, koi |
| † Dactylioceras | ribbed jurassic ammonite |
| Danaus | butterfly, monarch, monarch butterfly |
| Dasyatis | common stingray |
| Dasypus | armadillo, nine-banded armadillo |
| Dasyurus | quoll |
| † Deinonychus | terrible-clawed hunter |
| † Deinosuchus | basal eusuchian |
| † Deinotherium | hoe-tusked giant |
| Delphinapterus | beluga, beluga whale, white whale |
| Demodex | demodex mite, eyelash mite, face mite |
| Dendroaspis | mamba |
| Dendrobates | dyeing poison frog |
| Desmodus | vampire bat |
| † Desmostylus | hippo-like sea grazer |
| † Diadectes | early giant plant-eater |
| Dibamus | blind skink |
| † Dickinsonia | ediacaran quilted animal |
| Didelphis | american opossum, opossum, possum |
| † Dilophosaurus | double-crested theropod |
| † Dimetrodon | sail-backed predator |
| † Dinocephalosaurus | long-necked marine hunter |
| Dinomys | pacarana |
| † Dinopithecus | baboon, giant baboon |
| † Dinornis | giant moa, moa |
| Diomedea | great albatross |
| † Diplocaulus | boomerang-headed amphibian |
| † Diplodocus | long-necked sauropod |
| † Diprotodon | rhino-sized marsupial |
| † Doedicurus | club-tailed glyptodont |
| † Doryaspis | saw-snouted armored jawless fish |
| Draco | flying lizard |
| † Drepanaspis | flat shovel-headed jawless fish |
| Dromaius | emu, emus |
| Dromiciops | monito del monte |
| Drosophila | fruit fly, vinegar fly |
| Dryocopus | black woodpecker, pileated, pileated woodpecker, woodpecker |
| † Dryopithecus | miocene great ape |
| Dugong | (scientific name only) |
| † Dunkleosteus | armored giant |
| † Ectopistes | passenger pigeon |
| † Edaphosaurus | harmless sail-back |
| † Edmontosaurus | flat-headed hadrosaur |
| † Elasmosaurus | super-long-necked plesiosaur |
| Electrophorus | electric eel |
| Elephas | asian elephant, elephant, indian elephant |
| † Elginia | horned pareiasaur |
| Embia | silk-spinning webspinner |
| † Eobasileus | tusked six-horned mammal |
| † Eosimias | tiny early primate |
| Ephemera | burrowing mayfly |
| Equus | ass, donkey, horse, pony, wild ass, zebra |
| Erethizon | north american porcupine |
| Erinaceus | european hedgehog, hedgehog |
| † Eryops | giant amphibian |
| Esox | muskellunge, northern pike |
| Eubalaena | true right whale |
| Eublepharis | leopard gecko |
| Eunectes | anaconda |
| Euphausia | antarctic, northern krill |
| † Eurypterus | common sea scorpion |
| Exocoetus | flying fish |
| Falco | falcon, kestrel, peregrine falcon, true falcon |
| Felis | cat, domestic cat, house cat, kitten, small cat, wildcat |
| Fratercula | puffin |
| Fregata | frigatebird |
| Fringilla | chaffinch |
| Gadus | atlantic, pacific cod |
| Galeodes | giant camel spider |
| Galeopterus | sunda colugo |
| Gallus | chicken, hen, junglefowl, rooster |
| † Gansus | early water bird |
| Gavia | common loon, common loon diver, other diver |
| Gavialis | gharial |
| Gazella | gazelle |
| Gekko | gecko, tokay gecko |
| Geococcyx | roadrunner |
| † Gigantopithecus | giant ape |
| Giraffa | giraffe, giraffe specy |
| † Glyptodon | car-sized glyptodont, glyptodont |
| † Gobiatherium | hornless asian uintathere |
| † Gorgonops | gorgon-faced therapsid |
| Gorilla | gorilla specy |
| Grus | typical crane |
| Gulo | wolverine |
| Gymnothorax | giant, giant moray, green moray |
| Haliaeetus | bald, bald eagle, eagle, sea eagle |
| † Hallucigenia | spiny lobopodian |
| Harpia | eagle, harpy eagle |
| † Helicoprion | buzz saw shark, buzz-saw-toothed fish, buzzsaw shark |
| Helix | garden snail, roman snail, snail |
| Heloderma | beaded lizard, gila monster |
| Hemitheconyx | african fat-tailed gecko |
| † Henodus | box-shaped placodont |
| † Heracles | giant new zealand parrot |
| Herpestes | typical mongoose |
| † Hesperornis | flightless toothed diver |
| Hieraaetus | booted eagle, eagle, haast's eagle |
| Hippocampus | sea horse, seahorse, seahorse specy |
| Hippoglossus | halibut |
| Hippopotamus | common hippo, hippo |
| Hirudo | leech, medicinal leech |
| Hirundo | barn swallow |
| Holothuria | tropical sea cucumber |
| Homo | homo sapien, human, man, neanderthal, person, woman |
| Huso | beluga sturgeon |
| † Hyaenodon | hyena-like predator |
| Hydrochoerus | capybara |
| † Hydrodamalis | sea cow, steller's sea cow |
| Hydrophis | true sea snake |
| Hyla | common treefrog |
| Hylobates | gibbon, lar gibbon |
| † Hylonomus | early reptile |
| † Hypsognathus | cheek-spiked parareptile |
| † Ichthyornis | toothed seabird |
| † Ichthyosaurus | dolphin-shaped reptile |
| † Ichthyostega | seven-fingered tetrapod |
| † Ichthyotitan | whale-sized ichthyosaur |
| Ictalurus | blue catfish, channel |
| Iguana | green iguana |
| † Iguanodon | thumb-spiked herbivore |
| † Inostrancevia | large sabre-toothed synapsid |
| Isurus | mako shark |
| Ixodes | deer tick |
| Jaculus | desert jerboa |
| † Jaekelopterus | giant sea scorpion, sea scorpion |
| † Josephoartigasia | giant rodent |
| † Kaprosuchus | boar-tusked crocodyliform |
| † Keichousaurus | small triassic marine reptile |
| † Kimberella | ediacaran slug-like bilaterian |
| Kiwa | yeti crab |
| † Koolasuchus | last-surviving temnospondyl |
| Lacerta | green lizard |
| Lama | alpaca, guanaco, llama |
| Lampris | moonfish, opah, opah - moonfish |
| Larus | typical gull |
| Laticauda | sea krait |
| † Leedsichthys | giant filter-feeding fish |
| Lemur | ring-tailed lemur |
| Lepidurus | tadpole shrimp of cold water |
| Lepisosteus | longnose, longnose gar, spotted gar |
| Lepus | hare, jackrabbit, snowshoe hare |
| Libellula | chaser dragonfly |
| † Limnoscelis | large predatory diadectomorph |
| Limulus | atlantic horseshoe crab, horseshoe crab |
| † Liopleurodon | giant sea predator |
| † Livyatan | raptorial sperm whale |
| Loligo | pencil squid, squid |
| † Longisquama | placement debated, plumed reptile, plumed reptile - placement debated |
| Lophius | monkfish |
| Loxodonta | african elephant, elephant |
| Lumbricus | common earthworm, earthworm, worm |
| Lutra | eurasian otter, otter |
| Lynx | bobcat |
| Macaca | macaque, rhesus monkey, snow monkey |
| † Macrauchenia | long-snouted litoptern |
| Macrochelys | alligator snapping turtle |
| Macropus | gray kangaroo, grey kangaroo, kangaroo |
| Macrotermes | mound-building termite |
| † Mammut | american mastodon, mastodon |
| † Mammuthus | mammoth, woolly mammoth |
| Manis | asian pangolin |
| Mantis | european mantis, praying mantis |
| Maratus | peacock spider |
| † Marrella | cambrian lace crab |
| † Mastodonsaurus | giant flat-headed amphibian |
| † Megaloceros | giant deer, irish elk |
| † Meganeura | giant griffinfly |
| † Meganeuropsis | largest griffinfly |
| Megaptera | humpback, humpback whale |
| † Megatherium | elephant-sized ground sloth, giant ground sloth, ground sloth |
| † Megazostrodon | early mammaliaform |
| Melanocetus | deep-sea anglerfish |
| Melanogrammus | haddock |
| Meleagris | turkey, wild turkey |
| Mellita | keyhole sand dollar |
| Mephitis | hooded skunk, skunk, striped, striped skunk |
| Meriones | jird, mongolian gerbil |
| Merops | bee-eater, typical bee-eater |
| Mesocricetus | golden hamster |
| † Mesonyx | wolf-like mesonychid |
| † Mesopithecus | colobine monkey |
| † Mesosaurus | freshwater swimming reptile |
| † Metriorhynchus | finned sea crocodyliform |
| † Microraptor | four-winged raptor |
| † Miracinonyx | american cheetah |
| Moloch | thorny devil |
| Monodon | narwhal |
| † Mosasaurus | giant sea reptile |
| † Mullerornis | slender elephant bird |
| Mus | house mouse, mouse |
| Mustela | ermine, ferret, mink, stoat, weasel |
| Myliobatis | common eagle ray |
| Myocastor | coypu, nutria, nutria coypu |
| Myotis | mouse-eared bat |
| Myrmecophaga | anteater, giant anteater |
| Myrmeleon | antlion |
| Myxine | atlantic hagfish |
| Naja | cobra, king cobra, true cobra |
| Necturus | mudpuppy, waterdog |
| † Nigersaurus | broad-mouthed plant-eater |
| † Nimbacinus | early thylacine |
| Notoryctes | northern marsupial mole, southern, southern mole |
| Nycticebus | slow loris |
| Odontodactylus | peacock mantis shrimp, relative |
| Okapia | okapi |
| † Olenoides | spiny cambrian trilobite |
| † Onchopristis | giant saw-snouted ray |
| Oncorhynchus | pacific salmon, rainbow trout, salmon, trout |
| † Opabinia | five-eyed cambrian oddity |
| † Ophiacodon | semi-aquatic synapsid |
| † Ophthalmosaurus | huge-eyed deep diver |
| Opisthocomus | hoatzin |
| Orcinus | killer whale, orca |
| Oreochromis | tilapia |
| Oryctolagus | bunny, european rabbit, rabbit |
| Ostrea | flat oyster |
| Otis | great bustard |
| † Otodus | meg, megalodon, megalodon shark |
| Ouroborus | armadillo girdled lizard |
| Ovis | bighorn sheep, lamb, ram, sheep |
| † Pachycephalosaurus | thick-skulled dome head |
| † Pachyrukhos | rabbit-like notoungulate |
| † Pakicetus | stem whale |
| † Palaeoloxodon | straight-tusked elephant |
| † Palaeophis | giant sea snake |
| † Palorchestes | clawed marsupial tapir |
| Pan | bonobo, bonobo specy, chimp, chimpanzee, chimpanzee specy |
| Pandinus | emperor scorpion, scorpion |
| Panthera | big cat, jaguar, leopard, lion, snow leopard, tiger |
| Papio | baboon |
| † Paraceratherium | largest land mammal |
| † Parapuzosia | largest ammonite |
| † Parasaurolophus | tube-crested hadrosaur |
| Parus | great tit |
| Pavo | peacock, peafowl, peahen |
| Pecten | king scallop |
| Pediculus | body louse, human head |
| † Pelagornis | bony-toothed bird, giant-winged sea bird, pelagornithid |
| Pelecanus | pelican |
| Penaeus | prawn, shrimp, tiger prawn |
| Perameles | long-nosed bandicoot |
| Perca | european, yellow perch |
| Peripatoides | new zealand velvet worm |
| Periplaneta | american cockroach, cockroach, roach |
| † Perucetus | colossal early whale |
| Petaurus | sugar glider |
| Petromyzon | sea lamprey |
| Phalacrocorax | cormorant |
| Phalangium | common harvestmen |
| Pharomachrus | quetzal |
| † Phascolonus | giant wombat |
| Phelsuma | day gecko |
| Phidippus | bold jumping spider |
| Phoca | harbor seal, harbour seal, seal |
| Phocoena | harbour porpoise, vaquita |
| Phoenicopterus | american flamingo, flamingo, greater, greater flamingo |
| † Phorusrhacos | giant terror bird |
| Phryganistria | giant stick insect |
| Phrynosoma | horned lizard |
| Phrynus | tailless whip scorpion |
| Phycodurus | leafy seadragon |
| Phyllobates | golden poison frog |
| Pica | magpie, magpy |
| † Pikaia | basal chordate |
| † Pinguinus | great auk |
| † Plateosaurus | triassic plant-eater |
| † Platybelodon | shovel-tusked proboscidean |
| † Plesiosaurus | long-necked sea reptile |
| Plethodon | woodland salamander |
| Pleuronectes | european plaice |
| Podiceps | eared grebe, great crested, great crested grebe |
| Pogona | bearded dragon |
| Polypterus | bichir |
| Pongo | orang utan, orangutan, orangutan specy |
| Praya | giant siphonophore |
| Priodontes | giant armadillo |
| Prionace | blue shark |
| † Prionosuchus | giant crocodile-like amphibian |
| Procavia | rock hyrax |
| † Procoptodon | short-faced kangaroo |
| Procyon | raccoon, raccoon specy |
| † Prolacerta | early prolacertiform |
| Proteus | olm |
| † Protoceratops | frilled early ceratopsian |
| † Protocetus | early semiaquatic whale |
| † Protosphyraena | swordfish-like pachycormid |
| † Psittacosaurus | parrot-beaked dinosaur |
| † Pteranodon | crested pterosaur |
| † Pteraspis | spined armored jawless fish |
| Pterocles | old world sandgrouse |
| † Pterodactylus | winged reptile |
| Pterois | lionfish |
| Pterophyllum | freshwater angelfish |
| Pteropus | flying fox, flying fox specy, fruit bat |
| Puma | cougar, jaguarundis, mountain lion, panther |
| Pygocentrus | piranha, red-bellied piranha |
| Python | true python |
| † Quetzalcoatlus | largest flying animal |
| Raja | thornback skate |
| Ramphastos | large toucan, toco toucan, toucan |
| Rana | common brown frog, common frog, frog |
| Rangifer | caribou, reindeer |
| † Raphus | dodo |
| Rattus | black rat, brown rat, rat |
| Regalecus | giant oarfish |
| Rhacodactylus | gargoyle gecko, new caledonian giant, new caledonian giant gecko |
| † Rhamphorhynchus | long-tailed pterosaur |
| Rhinella | cane toad, toad |
| Rhinoceros | indian, indian rhino, javan rhino, rhino |
| Rhynchocyon | giant elephant shrew |
| Salamandra | fire salamander |
| Salmo | atlantic salmon, brown trout, salmon, trout |
| Salpa | chain salp |
| Salvator | tegus |
| Sander | walleye, zander |
| Sarcophilus | tasmanian devil |
| † Sarcosuchus | giant crocodyliform |
| Sardina | european pilchard |
| Sauromalus | chuckwalla |
| Scarabaeus | dung beetle, sacred scarab, scarab |
| Sceloporus | fence, fence lizard, spiny lizard |
| Schistocerca | desert locust, grasshopper, locust |
| Sciurus | gray squirrel, grey squirrel, red squirrel, squirrel, tree squirrel |
| Scolopendra | tropical giant centipede |
| Scomber | atlantic, atlantic mackerel, chub mackerel |
| Setophaga | wood-warbler |
| † Seymouria | reptile-like tetrapod |
| † Sharovipteryx | hindwing glider |
| † Shastasaurus | toothless giant ichthyosaur |
| † Shonisaurus | bus-sized ichthyosaur |
| Silurus | wel catfish |
| † Sivapithecus | ape, ape - previously known as ramapithecus, previously known as ramapithecus |
| † Sivatherium | moose-like giraffid |
| † Smilodon | saber tooth tiger, saber-toothed cat, sabertooth, sabertooth tiger, sabre-toothed cat |
| Smutsia | african ground pangolin |
| Solenopsis | ant, fire ant |
| Sorex | long-tailed shrew |
| Sphyrna | great, great hammerhead, hammerhead, hammerhead shark, scalloped hammerhead |
| † Spinosaurus | sail-backed hunter |
| † Spriggina | ediacaran segmented animal |
| † Stegosaurus | plated back |
| † Stereosternum | slender mesosaur |
| † Stethacanthus | anvil shark, anvil-finned shark relative, ironing board shark |
| † Sthenurus | giant short-faced kangaroo |
| Strigops | kakapo |
| Strombus | fighting, fighting conch, pink conch |
| Strongylocentrotus | purple sea urchin, sea urchin, urchin |
| Sturnus | common starling |
| † Styracosaurus | spike-frilled ceratopsian |
| Suricata | meerkat |
| Sus | boar, hog, pig, wild boar |
| Synanceia | stonefish |
| Tachyglossus | echidna, short-beaked echidna, spiny anteater |
| † Taeniolabis | beaver-sized multituberculate |
| Takifugu | fugu pufferfish |
| Talpa | european mole, mole |
| Tamias | chipmunk |
| † Tanystropheus | giraffe-necked reptile |
| † Tarbosaurus | alarming lizard |
| Tauraco | green turaco |
| Tenrec | common tenrec |
| Tetraodon | freshwater pufferfish |
| Theraphosa | goliath birdeater, tarantula |
| † Therizinosaurus | giant clawed plant-eater |
| † Thoatherium | one-toed litoptern |
| † Thrinaxodon | burrowing early cynodont |
| Thunnus | bluefin, bluefin tuna, tuna, yellowfin tuna |
| † Thylacinus | tasmanian tiger, tasmanian wolf, thylacine |
| † Thylacoleo | marsupial lion |
| † Tiktaalik | fishapod |
| Tiliqua | blue-tongued skink |
| Tinamus | great tinamous |
| † Titanis | north american terror bird |
| † Titanoboa | giant boid |
| Tomistoma | false gharial |
| † Torosaurus | giant-frilled ceratopsid |
| † Toxodon | rhino-like notoungulate |
| Trachemys | slider turtle |
| † Triceratops | three-horned |
| Triops | shield shrimp, triop - shield shrimp |
| Troglodytes | house, house wren, winter wren |
| † Tullimonstrum | placement debated, tully monster, tully monster - placement debated |
| Tupaia | common treeshrew |
| Turdus | american robin, blackbird, robin, thrush |
| Tursiops | bottlenose dolphin, dolphin |
| † Tylosaurus | giant mosasaur |
| Typhlonectes | rubber eel |
| † Tyrannosaurus | t rex, trex, tyrant king |
| † Uintatherium | six-horned mammal |
| Uromastyx | spiny-tailed lizard, uro |
| Ursus | bear, black bear, brown, brown bear, grizzly, grizzly bear, polar bear |
| † Utahraptor | giant sickle-clawed raptor |
| Vampyroteuthis | vampire squid |
| Varanus | komodo dragon, megalania, monitor, monitor lizard |
| † Velociraptor | feathered hunter, raptor |
| Vipera | true viper |
| Vombatus | common wombat, wombat |
| Vulpes | arctic fox, fennec fox, fox, red fox, true fox |
| Vultur | andean condor, condor |
| † Wakaleo | miocene marsupial lion |
| † Westlothiana | early stem amniote, lizzie, lizzie the lizard |
| † Wiwaxia | scaly cambrian slug |
| Xenopus | african clawed frog |
| Zaglossus | long-beaked echidna |
| Zalophus | california sea lion, sea lion |
| † Zhuchengtyrannus | zhucheng tyrant |
| † Zygolophodon | miocene mastodon |
| † Zygomaturus | bull-sized diprotodontid |

## Groups you can ask about (639)

Ask "Is it a [name]?" or "Is it in [name]?" with the scientific name or any name listed.

| Group | Rank | Names besides the scientific name |
|---|---|---|
| † Abelisauridae | family | short-armed theropod |
| Acari | subclass | mite, tick |
| Accipitridae | family | eagle, hawk |
| Accipitriformes | order | eagle, hawk |
| Acerentomidae | family | proturan |
| Acipenseridae | family | sturgeon |
| Acipenseriformes | order | paddlefish, sturgeon |
| Acrididae | family | short-horned grasshopper |
| Acrodonta | clade | agama, chameleon |
| Acroporidae | family | stony coral |
| Actiniidae | family | sea anemone |
| Actinopterygii | class | ray-finned fish |
| † Aepyornithidae | family | elephant bird |
| Afrosoricida | order | golden mole, tenrec |
| Afrotheria | superorder | elephant, kin, manatee |
| Agamidae | family | agama, dragon lizard |
| Ailuridae | family | red panda |
| Alcedinidae | family | kingfisher |
| Alcidae | family | auk, puffin |
| Alligatoridae | family | alligator, caiman |
| † Allosauridae | family | allosaur theropod |
| Amblypygi | order | whip spider |
| Ambystomatidae | family | mole salamander |
| † Amebelodontidae | family | shovel-tusker |
| Amiiformes | order | bowfin |
| † Ammonoidea | subclass | ammonite |
| Amniota | clade | amniotic egg |
| Amphibia | class | frog, salamander |
| † Amphicyonidae | family | bear dog |
| Amphioxiformes | order | lancelet |
| Amphiumidae | family | amphiuma |
| Anatidae | family | duck, goose |
| Anguidae | family | glass lizard |
| Anguillidae | family | freshwater eel |
| Anguilliformes | order | eel |
| Anguimorpha | clade | gila monster, glass lizard, monitor |
| Animalia | root | kingdom |
| † Ankylosauridae | family | club-tailed armored dinosaur |
| Annelida | phylum | segmented worm |
| Anseriformes | order | waterfowl |
| Antedonidae | family | feather star family |
| Anthozoa | class | anemone, coral |
| Anura | order | frog, toad |
| † Anurognathidae | family | short-faced pterosaur |
| Aphididae | family | aphid family |
| Apidae | family | bee |
| Apodidae | family | swift |
| Apodiformes | order | hummingbird, swift |
| Apterygidae | family | kiwis |
| Arachnida | class | scorpion, spider |
| Araneae | order | spider |
| Archaea | domain | domain |
| Architeuthidae | family | giant squid family |
| Archosauria | clade | ruling reptile |
| Archosauromorpha | clade | archosaur, their relative |
| Ardeidae | family | egret family, heron |
| Arionidae | family | slug |
| Armadillidiidae | family | pill woodlouse family |
| Arthropoda | phylum | jointed limb |
| Ascidiidae | family | sea squirt |
| Asteriidae | family | common sea star family |
| Asteroidea | class | sea star |
| Atelidae | family | howler monkey, spider, spider monkey |
| Aves | class | living dinosaur |
| Avialae | clade | bird, their closest extinct kin |
| † Azhdarchidae | family | giant pterosaur |
| Bacteria | domain | domain |
| Balaenicipitidae | family | shoebill family |
| Balaenidae | family | right whale |
| Balaenopteridae | family | rorqual whale |
| Balanidae | family | acorn barnacle family |
| Balanomorpha | order | acorn barnacle |
| Balistidae | family | triggerfish |
| † Basilosauridae | family | fully aquatic early whale |
| Batoidea | superorder | ray, skate |
| Beloniformes | order | flying fish, needlefish |
| Bilateria | clade | bilateral animal |
| Bivalvia | class | clam, mussel, scallop |
| Blattodea | order | cockroach, termite |
| Boidae | family | boa |
| Bovidae | family | antelope, cattle |
| Brachiopoda | phylum | lamp shell |
| Bradypodidae | family | three-toed sloth |
| Branchiopoda | class | brine, fairy, tadpole shrimp |
| Branchiostomatidae | family | lancelet family |
| Bryozoa | phylum | moss animal |
| Bucerotidae | family | hornbill family |
| Bucerotiformes | order | hoopoe, hornbill |
| Bufonidae | family | true toad |
| Cacatuidae | family | cockatoo |
| Caeciliidae | family | common caecilian |
| Calcarea | class | chalky sponge |
| Camelidae | family | camel, llama |
| Campodeidae | family | dipluran |
| Canidae | family | dog, wolf |
| Caprimulgiformes | order | nightjar |
| Carabidae | family | ground beetle |
| Carcharhinidae | family | requiem shark |
| Carcharhiniformes | order | ground shark |
| Cardinalidae | family | cardinal, grosbeak |
| Cariamidae | family | seriema |
| Cariamiformes | order | seriema, terror bird |
| Carnivora | order | carnivorous mammal |
| Castoridae | family | beaver |
| Casuariidae | family | cassowary, emus |
| Cathartidae | family | condor, vulture |
| Cathartiformes | order | new world vulture |
| Caudata | order | newt, salamander |
| Caviidae | family | capybara, cavy |
| Cebidae | family | capuchin, marmoset, squirrel monkey |
| Cephalochordata | subphylum | lancelet |
| Cephalopoda | class | nautilus, octopus, squid |
| Ceratodontiformes | order | living lungfish |
| † Ceratopsia | clade | horned dinosaur, kin |
| † Ceratopsidae | family | horned dinosaur |
| Cercopithecidae | family | old world monkey |
| Cervidae | family | deer |
| Cetacea | clade | dolphin, porpoise, whale |
| Cetartiodactyla | order | ungulate, whale |
| Cetorhinidae | family | basking shark family |
| † Chaeropodidae | family | pig-footed bandicoot |
| Chaetognatha | phylum | arrow worm |
| Chamaeleonidae | family | chameleon |
| Characidae | family | characin, tetra |
| Characiformes | order | piranha, relative, tetra |
| Charadriiformes | order | auk, gull, shorebird |
| Chelicerata | subphylum | arachnid, horseshoe crab |
| Cheloniidae | family | sea turtle |
| Chelydridae | family | snapping turtle |
| Chilopoda | class | centipede |
| Chinchillidae | family | chinchilla, viscacha |
| Chirodropida | order | many-tentacled box jelly |
| Chirodropidae | family | box jellyfish family |
| Chiroptera | order | bat |
| Chlamydoselachidae | family | frilled shark family |
| Chlamyphoridae | family | fairy armadillo, giant, giant armadillo |
| Choloepodidae | family | two-toed sloth |
| Chondrichthyes | class | ray, shark |
| Chordata | phylum | notochord animal |
| Cichlidae | family | cichlid |
| Cichliformes | order | cichlid, convict blenny |
| Ciconiidae | family | stork family |
| Ciconiiformes | order | stork |
| Cingulata | order | armadillo, glyptodont |
| Cirolanidae | family | marine scavenging isopod |
| Cirripedia | subclass | barnacle |
| Clupeidae | family | herring, sardine |
| Clupeiformes | order | anchovy, herring |
| Cnidaria | phylum | coral, jelly |
| Coelacanthiformes | order | coelacanth |
| Coleoptera | order | beetle |
| Coliiformes | order | mousebird |
| Collembola | class | springtail |
| Colubridae | family | typical snake |
| Columbidae | family | dove, dove family, pigeon |
| Columbiformes | order | dove, pigeon |
| Comatulida | order | feather star |
| Conidae | family | cone snail |
| Copepoda | class | copepod |
| Coraciiformes | order | bee-eater, kingfisher |
| Cordylidae | family | girdled lizard |
| Corvidae | family | crow, raven |
| † Corynexochida | order | corynexochid trilobite |
| Cricetidae | family | hamster, lemming, vole |
| Crinoidea | class | feather star, sea lily |
| Crocodylia | order | crocodilian |
| Crocodylidae | family | crocodile |
| Crocodylomorpha | clade | crocodylian-line archosaur |
| Crustacea | subphylum | crab, paraphyletic group, shrimp |
| Cryptobranchidae | family | giant salamander |
| Ctenophora | phylum | comb jelly |
| Cubozoa | class | box jellyfish |
| Cuculidae | family | cuckoo family |
| Cuculiformes | order | cuckoo, roadrunner |
| Culicidae | family | mosquitoe |
| Cyaneidae | family | lion's mane jelly |
| Cyclostomata | clade | jawless fish |
| Cymothoidae | family | parasitic isopod family |
| Cyprinidae | family | carp, minnow |
| Cypriniformes | order | carp, loach, minnow |
| Dactyloidae | family | anole |
| Dasyatidae | family | stingray |
| Dasypodidae | family | long-nosed armadillo |
| Dasyuridae | family | dasyurid |
| Dasyuromorphia | order | quoll, tasmanian devil |
| Daubentoniidae | family | aye-aye, aye-aye family, lemur |
| Decapoda | order | crab, lobster, shrimp |
| † Deinotheriidae | family | down-tusked proboscidean |
| Delphinidae | family | dolphin |
| Demodecidae | family | hair follicle mite family |
| Demospongiae | class | bath sponge, demosponge |
| Dendrobatidae | family | poison frog |
| Dermochelyidae | family | leatherback turtle |
| Dermoptera | order | colugo, colugo - flying lemur, flying lemur |
| † Desmostylia | order | desmostylian, desmostylian - placement debated, placement debated |
| Deuterostomia | clade | deuterostome clade |
| † Diadectomorpha | order | closest amniote relative |
| Dibamia | clade | blind lizard |
| † Dicraeosauridae | family | short-necked sauropod |
| Didelphidae | family | opossum family |
| Didelphimorphia | order | opossum |
| Didemnidae | family | colonial tunicate |
| † Dinocaridida | clade | early arthropod relative |
| † Dinocerata | order | horned uintathere |
| Dinomyidae | family | giant relative, pacarana |
| † Dinornithidae | family | moa |
| Dinosauria | clade | bird included, dinosaur, dinosaur - bird included |
| Diodontidae | family | porcupinefish |
| Diomedeidae | family | albatross family |
| Diplodactylidae | family | australasian gecko |
| † Diplodocidae | family | whip-tailed sauropod |
| Diplopoda | class | millipede |
| Diplura | class | two-pronged bristletail |
| Dipnoi | subclass | lungfish |
| Dipodidae | family | jerboa |
| Diprotodontia | order | kangaroo, koala, wombat |
| † Diprotodontidae | family | giant wombat relative |
| Diptera | order | true fly |
| † Dorypygidae | family | dorypygid trilobite |
| † Dromaeosauridae | family | dromaeosaur, raptor, raptor dinosaur |
| Drosophilidae | family | fruit fly |
| Dugongidae | family | dugong, sea cow |
| Ecdysozoa | clade | molting clade |
| Echimyidae | family | nutria, spiny rat |
| Echinodermata | phylum | star, urchin |
| Echinoidea | class | sand dollar, sea urchin |
| † Edaphosauridae | family | sail-backed herbivore |
| Elapidae | family | cobra |
| † Elasmosauridae | family | giant long-necked plesiosaur |
| Elephantidae | family | elephant family |
| Embiidae | family | webspinner family |
| Embioptera | order | webspinner |
| † Embrithopoda | order | embrithopod |
| Emydidae | family | pond turtle |
| Entognatha | clade | non-insect hexapod |
| Entomobryidae | family | slender springtail |
| † Eosimiidae | family | early anthropoid |
| Ephemeroptera | order | mayfly |
| Equidae | family | horse, zebra |
| Erethizontidae | family | new world porcupine |
| Erinaceidae | family | hedgehog |
| Esocidae | family | pickerel family, pike |
| Esociformes | order | mudminnow, pike |
| Euarchontoglires | superorder | primate, rabbit, rodent |
| Eublepharidae | family | eyelid gecko |
| Eukaryota | domain | arising from archaea, domain, domain arising from archaea |
| Eulipotyphla | order | hedgehog, shrew |
| Eumetazoa | clade | true tissue |
| Euphausiacea | order | krill |
| Eupleridae | family | malagasy carnivoran |
| † Eurypterida | order | sea scorpion |
| Eusuchia | clade | advanced crocodyliform |
| Falconidae | family | caracara family, falcon |
| Falconiformes | order | caracara, falcon |
| Felidae | family | cat |
| Forcipulatida | order | pincer-bearing sea star |
| Formicidae | family | ant |
| Fringillidae | family | finch |
| Fungi | kingdom | (scientific name only) |
| Gadidae | family | true cod |
| Gadiformes | order | cod, relative |
| Galliformes | order | gamebird |
| Galloanserae | clade | gamebird, waterfowl |
| Gastropoda | class | slug, snail |
| Gavialidae | family | gharial |
| Gaviiformes | order | diver, loon, loon - diver |
| Gekkonidae | family | gecko |
| Gekkota | clade | gecko |
| Giraffidae | family | giraffe, okapis |
| † Glyptodontidae | family | giant armored glyptodont, glyptodont |
| Gnathostomata | clade | jawed vertebrate |
| † Gorgonopsidae | family | sabre-toothed synapsid |
| Gorillini | tribe | gorilla |
| Gruidae | family | crane family |
| Gruiformes | order | crane, rail |
| Gymnophiona | order | caecilian |
| Gymnotidae | family | electric knifefish family |
| Gymnotiformes | order | knifefish |
| † Hadrosauridae | family | duck-billed dinosaur, duckbill, hadrosaur |
| Helicidae | family | land snail |
| Helodermatidae | family | venomous beaded lizard |
| Hemichordata | phylum | acorn worm |
| Hemiptera | order | true bug |
| † Henodontidae | family | turtle-like placodont |
| Herpestidae | family | meerkat, mongoose |
| † Hesperornithidae | family | hesperornithid diver |
| † Hesperornithiformes | order | toothed diving bird |
| Heterocephalidae | family | naked mole-rat family |
| Hexactinellida | class | glass sponge |
| Hexanchiformes | order | cow, cow shark, frilled shark |
| Hexapoda | subphylum | six-legged arthropod |
| Hippopotamidae | family | hippo |
| Hirudinidae | family | leech |
| Hirundinidae | family | martin, swallow |
| Holocephali | subclass | chimaera, chimaera - ghost shark, ghost shark |
| Holothuriidae | family | sea cucumber family |
| Holothuroidea | class | sea cucumber |
| Hominidae | family | great ape |
| Homininae | subfamily | african ape, human |
| Hominini | tribe | chimpanzee, human |
| Homoscleromorpha | class | encrusting sponge |
| Hyaenidae | family | hyena |
| † Hyaenodonta | order | hyaenodont |
| Hydridae | family | freshwater hydra |
| Hydrozoa | class | hydra, siphonophore |
| Hylidae | family | tree frog |
| Hylobatidae | family | gibbon, siamang |
| Hymenoptera | order | ant, bee, wasp |
| Hyperoartia | class | lamprey |
| Hyracoidea | order | hyrax |
| † Ichthyornithidae | family | ichthyornis family |
| † Ichthyornithiformes | order | toothed seabird |
| † Ichthyosauria | order | fish-shaped sea reptile |
| † Ichthyosauridae | family | classic ichthyosaur |
| † Ichthyostegalia | clade | early devonian tetrapod, early devonian tetrapod informal group, informal group |
| Ictaluridae | family | north american catfish |
| Iguania | clade | chameleon, dragon, iguana |
| Iguanidae | family | iguana |
| † Iguanodontidae | family | thumb-spiked dinosaur |
| Insecta | class | true insect |
| Isopoda | order | isopod, woodlice |
| Ixodida | order | tick |
| Ixodidae | family | hard tick family |
| Julidae | family | millipede family |
| Lacertidae | family | wall lizard |
| Lacertilia | suborder | lizard |
| Lacertoidea | clade | kin, tegus, wall lizard |
| Lagomorpha | order | hare, rabbit |
| Lamnidae | family | great white, mako |
| Lamniformes | order | mackerel shark |
| Lampriformes | order | oarfish, opah |
| Laridae | family | gull, tern |
| Latimeriidae | family | living coelacanth family |
| Laurasiatheria | superorder | bat, carnivore, hoofed mammal, whale |
| Lemuridae | family | lemur |
| Lepidoptera | order | butterfly, moth |
| Lepisosteiformes | order | gar |
| Leporidae | family | hare family, rabbit |
| Libellulidae | family | chaser dragonfly, skimmer, skimmer dragonfly |
| Limulidae | family | horseshoe crab family |
| Lissamphibia | clade | modern amphibian |
| † Litopterna | order | south american hoofed mammal |
| Loliginidae | family | squid |
| Lophiidae | family | goosefish |
| Lophiiformes | order | anglerfish |
| Lophotrochozoa | clade | spiral-cleaving clade |
| Lorisidae | family | angwantibo, loris, potto |
| LUCA | root | common ancestor |
| Lumbricidae | family | earthworm |
| Macropodidae | family | kangaroo, wallaby |
| Macroscelidea | order | elephant shrew, elephant shrew - sengis, sengis |
| Malacostraca | class | crab, shrimp, woodlice |
| Mammalia | class | hair, milk |
| Mammaliaformes | clade | early mammal ancestor |
| † Mammutidae | family | mastodon |
| Manidae | family | pangolin family |
| Maniraptora | clade | bird included, maniraptoran, maniraptoran - bird included |
| Mantodea | order | praying mantis |
| † Marginocephalia | clade | dome-headed dinosaur, horned, horned dinosaur |
| Marsupialia | infraclass | marsupial, marsupial - pouched, pouched |
| † Meganisoptera | order | griffinfly |
| † Megatheriidae | family | giant ground sloth |
| Melanocetidae | family | black seadevil |
| Mellitidae | family | sand dollar |
| Mephitidae | family | skunk |
| Meropidae | family | bee-eater |
| † Mesonychia | order | wolf-like hoofed mammal |
| † Mesosauria | order | early aquatic reptile |
| Microbiotheria | order | monito del monte |
| Mitsukurinidae | family | goblin shark family |
| Mobulidae | family | manta ray |
| Molidae | family | ocean sunfish |
| Mollusca | phylum | clam, snail, squid |
| Monodontidae | family | beluga, narwhal |
| Monotremata | order | egg-laying, monotreme, monotreme - egg-laying |
| † Mosasauridae | family | marine reptile |
| † Multituberculata | order | multituberculate |
| Muraenidae | family | moray eel |
| Muridae | family | mouse, rat |
| Musophagiformes | order | turaco |
| Mustelidae | family | otter, weasel |
| Myliobatidae | family | eagle ray |
| Myliobatiformes | order | eagle ray, stingray |
| Myriapoda | subphylum | centipede, millipede |
| Myrmecophagidae | family | giant anteater, tamandua |
| Mysticeti | suborder | baleen whale |
| Mytilidae | family | mussel |
| Myxini | class | hagfish |
| Myxinidae | family | hagfish family |
| Myxiniformes | order | hagfish |
| Nautilidae | family | nautilus |
| Nematoda | phylum | roundworm |
| Nemertea | phylum | ribbon worm |
| Neoaves | clade | all other living bird |
| Neoceratodontidae | family | australian lungfish family |
| Neuroptera | order | antlion, lacewing |
| † Nodosauridae | family | clubless armored dinosaur |
| Notoryctemorphia | order | marsupial mole |
| Notostraca | order | tadpole shrimp, triop |
| † Notoungulata | order | south american notoungulate |
| Nudibranchia | order | sea slug |
| Nymphalidae | family | brush-footed butterfly |
| Ochotonidae | family | pika |
| Octopodidae | family | octopus |
| Odobenidae | family | walrus |
| Odonata | order | damselfly, dragonfly |
| Odontoceti | suborder | toothed whale |
| Odontodactylidae | family | smashing mantis shrimp |
| Oegopsida | order | oceanic squid |
| Onychophora | phylum | velvet worm |
| † Ophiacodontidae | family | early synapsid |
| Ophiuridae | family | brittle star family |
| Ophiuroidea | class | brittle star |
| † Ophthalmosauridae | family | big-eyed ichthyosaur |
| Opiliones | order | daddy longleg, harvestmen, harvestmen - daddy longleg |
| Opisthocomiformes | order | hoatzin order |
| Opisthokonta | clade | animal, fungus |
| Orectolobiformes | order | carpet shark |
| † Ornithischia | order | beaked dinosaur |
| † Ornithopoda | clade | duck-bill, iguanodont |
| Ornithorhynchidae | family | platypus |
| Orthoptera | order | cricket, grasshopper |
| Orycteropodidae | family | aardvark family |
| Osteichthyes | clade | bony vertebrate |
| Osteoglossiformes | order | bonytongue |
| Ostreidae | family | oyster |
| Otariidae | family | fur seal, sea lion |
| Other eukaryotes | clade | protist lineage |
| Otidiformes | order | bustard |
| † Otodontidae | family | megatoothed shark family |
| † Pachycephalosauridae | family | dome-headed dinosaur |
| † Pachycormiformes | order | pachycormid fish |
| Palaeognathae | clade | ratite, tinamous |
| † Palaeopropithecidae | family | lemur, sloth lemur |
| † Palorchestidae | family | marsupial tapir |
| Panarthropoda | clade | arthropod, relative |
| Pancrustacea | clade | crustacean, hexapod |
| Pandionidae | family | osprey |
| Panina | subtribe | bonobo, chimpanzee |
| † Paraceratheriidae | family | giant hornless rhino |
| † Parareptilia | clade | parareptile lineage |
| Parazoa | clade | informal grouping, sponge-grade animal, sponge-grade animal - informal grouping |
| † Pareiasauridae | family | armored pareiasaur |
| Paridae | family | chickadee |
| Parulidae | family | new world warbler |
| Passeriformes | order | perching bird |
| Pectinidae | family | scallop |
| † Pelagornithidae | family | bony-toothed bird |
| Pelecanidae | family | pelican family |
| Pelecaniformes | order | heron, pelican |
| Penaeidae | family | prawn |
| Peramelemorphia | order | bandicoot |
| Peramelidae | family | true bandicoot |
| Percidae | family | true perch |
| Perciformes | order | perch, relative |
| Peripatopsidae | family | southern velvet worm |
| Perissodactyla | order | odd-toed ungulate |
| Petauridae | family | glider, possum |
| Petromyzontidae | family | northern lamprey family |
| Petromyzontiformes | order | lamprey |
| Phascolarctidae | family | koala |
| Phasianidae | family | pheasant, turkey |
| Phasmatodea | order | leaf insect, stick, stick insect |
| Phocidae | family | true seal |
| Phocoenidae | family | porpoise |
| Phoenicopteridae | family | flamingo family |
| Phoenicopteriformes | order | flamingo |
| † Pholidosauridae | family | long-snouted crocodyliform |
| Pholidota | order | pangolin |
| † Phorusrhacidae | family | terror bird |
| Phrynosomatidae | family | horned lizard, spiny, spiny lizard |
| Phthiraptera | order | louse |
| Phyllostomidae | family | leaf-nosed bat |
| Physaliidae | family | portuguese man o' war |
| Physeteridae | family | sperm whale |
| Picidae | family | woodpecker |
| Piciformes | order | toucan, woodpecker |
| Pilosa | order | anteater, sloth |
| Pipidae | family | tongueless frog |
| Placentalia | infraclass | eutherian, placental, placental - eutherian |
| † Placodermi | class | armored fish |
| Placozoa | phylum | placement debated, placozoan, placozoan - placement debated |
| Plantae | kingdom | plant |
| † Plateosauridae | family | early sauropodomorph |
| Platyhelminthes | phylum | flatworm |
| † Plesiosauria | order | long-necked sea reptile |
| † Plesiosauridae | family | plesiosaur |
| Plethodontidae | family | lungless salamander |
| Pleurodonta | clade | anole, iguana, kin |
| Pleuronectidae | family | righteye flounder |
| Pleuronectiformes | order | flatfish |
| † Pliosauridae | family | short-necked sea predator |
| Podicipediformes | order | grebe |
| Polyplacophora | class | chiton |
| Polypteriformes | order | bichir, reedfish |
| Ponginae | subfamily | orangutan |
| Porifera | phylum | sponge |
| Portunidae | family | swimming crab |
| Primates | order | grasping hand |
| Proboscidea | order | elephant |
| Procaviidae | family | hyrax family |
| Procellariiformes | order | albatross, petrel |
| † Procolophonidae | family | small beaked parareptile |
| Procyonidae | family | raccoon, relative |
| † Prolacertiformes | clade | long-necked archosauromorph |
| Proteidae | family | mudpuppy, olm |
| † Protoceratopsidae | family | early horned dinosaur |
| Protopteridae | family | african lungfish family |
| † Protostegidae | family | giant sea turtle |
| Protostomia | clade | protostome clade |
| † Prototaxites | kingdom | giant devonian organism |
| Protura | class | conehead |
| Pseudoscorpiones | order | pseudoscorpion |
| Psittacidae | family | true parrot |
| Psittaciformes | order | parrot |
| † Psittacosauridae | family | early ceratopsian |
| † Pteranodontidae | family | crested pterosaur |
| † Pteraspidomorpha | clade | armored jawless fish |
| Pteroclidiformes | order | sandgrouse |
| Pteropodidae | family | flying fox, fruit bat |
| † Pterosauria | order | flying reptile |
| Pycnogonida | class | sea spider |
| Pycnogonidae | family | sea spider family |
| Pythonidae | family | python |
| Rajidae | family | skate |
| Rajiformes | order | skate |
| Ramphastidae | family | toucan |
| Ranidae | family | true frog |
| † Rebbachisauridae | family | rebbachisaurid sauropod |
| Reptilia | clade | all reptile, all reptile bird included, bird included |
| Reptiliomorpha | clade | amniote, their stem relative |
| † Rhamphorhynchidae | family | long-tailed pterosaur |
| Rheidae | family | rhea |
| Rhincodontidae | family | whale shark |
| Rhinocerotidae | family | rhino, rhinoceros |
| Rhynchocephalia | order | tuatara |
| Rodentia | order | gnawing mammal |
| Sagittariidae | family | secretary bird family |
| Salamandridae | family | newt, true salamander |
| Salmonidae | family | salmon, trout |
| Salmoniformes | order | relative, salmon, trout |
| Salpidae | family | salp |
| Salticidae | family | jumping spider |
| Sarcopterygii | clade | lobe-finned branch |
| † Sauropoda | suborder | long-necked giant |
| † Sauropodomorpha | clade | long-necked plant-eater |
| Sauropsida | clade | bird, reptile |
| † Sauropterygia | clade | paddle-limbed sea reptile |
| Scandentia | order | treeshrew |
| Scarabaeidae | family | scarab beetle |
| Scincidae | family | skink |
| Scincoidea | clade | girdled lizard, skink |
| Sciuridae | family | squirrel |
| Scolopendridae | family | giant centipede family |
| Scolopendromorpha | order | scolopendromorph centipede |
| Scombridae | family | mackerel, tuna |
| Scombriformes | order | mackerel, relative, tuna |
| Scorpaeniformes | order | scorpionfish, stonefish |
| Scorpiones | order | scorpion |
| Scorpionidae | family | large scorpion family |
| Scyphozoa | class | true jellyfish |
| Selachii | superorder | true shark |
| Sepiidae | family | cuttlefish |
| Serpentes | suborder | snake |
| Serrasalmidae | family | pacus, piranha |
| † Shastasauridae | family | giant ichthyosaur |
| Siluridae | family | sheatfish |
| Siluriformes | order | catfish |
| Siphonaptera | order | flea |
| Siphonophorae | order | siphonophore |
| Sirenia | order | dugong, manatee |
| Solifugae | order | camel spider |
| Soricidae | family | shrew |
| Sphenacodontia | clade | mammal included, predatory synapsid, predatory synapsid - mammal included |
| † Sphenacodontidae | family | sail-backed predator |
| Spheniscidae | family | penguin family |
| Sphenisciformes | order | penguin |
| Sphenodontidae | family | tuatara family |
| Sphyrnidae | family | hammerhead shark |
| † Spinosauridae | family | sail-backed fish-eater |
| Squamata | order | lizard, snake |
| † Stegosauridae | family | plated dinosaur |
| Stichopodidae | family | warty sea cucumber |
| Stomatopoda | order | mantis shrimp |
| Strigidae | family | typical owl |
| Strigiformes | order | owl |
| Strombidae | family | true conch |
| Strongylocentrotidae | family | sea urchin |
| Struthionidae | family | ostrich |
| Struthioniformes | order | ratite, ratite - traditional broad sense, traditional broad sense |
| Sturnidae | family | myna, starling |
| Suidae | family | hog, pig |
| Suliformes | order | booby, cormorant, frigatebird |
| Synapsida | clade | mammal-line amniote |
| Syngnathidae | family | pipefish, seahorse |
| Syngnathiformes | order | relative, seahorse |
| Tachyglossidae | family | echidna |
| Talpidae | family | desman, mole |
| Tapiridae | family | tapir |
| Tardigrada | phylum | water bear |
| Tarsiidae | family | tarsier |
| † Temnospondyli | order | giant amphibian |
| † Teratornithidae | family | teratorn |
| Testudines | order | tortoise, turtle |
| Testudinidae | family | tortoise |
| Tetraodontidae | family | pufferfish |
| Tetraodontiformes | order | pufferfish, relative, sunfish |
| Tetrapoda | clade | four limb |
| Thecostraca | class | barnacle, relative |
| Theraphosidae | family | tarantula |
| Therapsida | clade | mammal included, mammal-line synapsid, mammal-line synapsid - mammal included |
| † Therizinosauridae | family | scythe-clawed theropod |
| Theropoda | clade | bird included, theropod, theropod - bird included |
| † Thylacinidae | family | thylacine |
| † Thylacoleonidae | family | marsupial lion |
| † Thyreophora | clade | armored, armored dinosaur, plated dinosaur |
| Tinamiformes | order | tinamous |
| Trichechidae | family | manatee family |
| † Trilobita | class | sea arthropod |
| Trionychidae | family | softshell turtle |
| Trochilidae | family | hummingbird |
| Troglodytidae | family | wren |
| Trogoniformes | order | quetzal, trogon |
| Trombidiformes | order | trombidiform mite |
| Tubulidentata | order | aardvark |
| Tunicata | subphylum | tunicate |
| Turdidae | family | thrush |
| Typhlonectidae | family | aquatic caecilian |
| † Tyrannosauridae | family | tyrant dinosaur family |
| Tytonidae | family | barn owl |
| Ulmaridae | family | moon jelly |
| Ursidae | family | bear |
| Varanidae | family | monitor lizard |
| Vertebrata | subphylum | backboned animal |
| Vespertilionidae | family | evening bat |
| Viperidae | family | viper |
| Vombatidae | family | wombat |
| Xenarthra | superorder | anteater, armadillo, sloth |
| Xiphosura | order | horseshoe crab |
