# Writes docs/twenty-questions-words.md: every word and name the 20 Questions game understands.
# Mirrors the matching rules in twenty-questions.html; rerun after changing the game or the tree:  py tools/list-twenty-questions-words.py
import io, json, re
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = io.open(ROOT + r'\twenty-questions-data.js', encoding='utf-8').read()
D = json.loads(t[t.find('= [') + 2:t.rfind(';')])
page = io.open(ROOT + r'\twenty-questions.html', encoding='utf-8').read()

IRREG = dict(re.findall(r"(\w+):'(\w+)'", re.search(r'const IRREG=\{([^}]*)\}', page).group(1)))
def sing(w):
    if w in IRREG: return IRREG[w]
    if len(w) < 4: return w
    if w.endswith('ies'): return w[:-3] + 'y'
    if re.search(r'(ches|shes|sses|xes|zes|uses|oses|ises)$', w): return w[:-2]
    if re.search(r'(us|ss|is)$', w): return w
    if w.endswith('s'): return w[:-1]
    return w
def norm(s):
    s = str(s or '').lower().replace('\u2019', '').replace("'", '').replace('&', ' and ')
    ws = [sing(w) for w in re.sub(r'[^a-z0-9]+', ' ', s).split()]
    return ' '.join(w[:-1] if len(w) > 3 and w.endswith('se') else w for w in ws)

DISPLAY = {}
def pretty(p):
    # readable singular form for the list (the game itself compares normalised forms)
    words = []
    for w in re.sub(r'[^a-z0-9\'\- ]+', ' ', p.lower()).split():
        if w.endswith("'s") or w.endswith('ros'): words.append(w); continue   # haast's, rhinoceros
        s = sing(w)
        if s != w and s + 'es' == w and re.search(r'(ois|oos|ous)$', s): s = s + 'e'   # porpoises -> porpoise, octopuses -> octopus
        words.append(s)
    return ' '.join(words)

def phrases(sub, extra):
    out = {}
    def put(p, v):
        k = norm(p)
        if k and out.get(k, 0) < v:
            out[k] = v; DISPLAY[k] = pretty(p)
    s = re.sub(r'^extinct\s+', '', sub, flags=re.I); s = re.sub(r'^the\s+', '', s, flags=re.I)
    put(s, 100)
    for e in extra: put(e, 95)
    inner = []
    s = re.sub(r'\(([^)]*)\)', lambda m: (inner.append(m.group(1)), ' ')[1], s)
    segs = re.split(r'\s+-\s+', s) + inner
    for seg in segs:
        pcs = [re.sub(r'^(extinct|the|incl\.?)\s+', '', x, flags=re.I).strip() for x in re.split(r'\s*,\s*|\s+&\s+|\s+and\s+', seg)]
        pcs = [p for p in pcs if p]
        single = len(pcs) == 1 and len(segs) == 1
        last = pcs[-1] if pcs else ''; head = last.split()[-1] if last else ''
        for pc in pcs:
            put(pc, 100 if single else 90)
            if pc != last and len(last.split()) > 1 and head.endswith('s') and not pc.endswith('s') and (' ' + head) not in pc:
                put(pc + ' ' + head, 90)
    return out

WORDS = dict(re.findall(r"(\w+):'(\w+)'", re.search(r'const WORDS=\{([^}]*)\}', page).group(1)))
VAGUE = re.findall(r"'([^']+)'", re.search(r'const VAGUE=new Set\(\[([^\]]*)\]\)', page).group(1))

L = []
w = L.append
w('# 20 Questions: words and names the game understands')
w('')
w('Generated from the game itself (`twenty-questions.html` and `twenty-questions-data.js`) on 2026-12-02. Rerun after changes: the list below is built from the same rules the game uses.')
w('')
w('## How a question is read')
w('')
w('1. Capital letters, `?` and `!` are ignored.')
w('2. These sentence starters are removed: **is / was / are / does / did / can / could / would / will** followed by **it / this / that / the animal / this animal / your animal / the genus / they / its**. Example: "Is it a cat?" becomes "a cat".')
w('3. These little words at the front are removed (repeatedly): a, an, the, some, kind of, type of, sort of, part of, in, inside, within, from, (a) member of, related to, considered, classified as, belong(s/ing) to, under, one of, of, any, (an) example of. Example: "in the cat family" becomes "cat family".')
w('4. A rank word at the end is removed: family, order, class, group, clade, genus, phylum, superorder, suborder, infraclass, subfamily, tribe. "cat family" becomes "cat".')
w('5. Plurals are turned into singulars, so "cats", "octopuses", "geese" and "wolves" work like "cat", "octopus", "goose" and "wolf".')
w('6. **Spelling help:** if a word is close to a name the game knows (1 to 3 letters off, depending on length), it shows a **Did you mean ...?** button that asks again with the right spelling. A misspelled guess that matches no genus also gets a suggestion and does not use a question.')
w('7. If nothing is left that the game recognises, it says it can\'t answer and **does not use a question**.')
w('')
w('## Extinct or alive')
w('')
w('| Words in the question | Answer is about |')
w('|---|---|')
w('| extinct, died out, dead, prehistoric, gone extinct, fossil only | Yes if it is extinct |')
w('| alive, living, extant, still around, exist(s) today, around today, still exist | Yes if it is alive today |')
w('| ...with "not", "n\'t" or "no longer" | the opposite |')
w('')
w('## Body questions')
w('')
w('These work in a question that also has **have / has / got / with** (e.g. "Does it have fur?").')
w('')
w('| Words | Means it is in |')
w('|---|---|')
for words, grp in [('fur, hair, furry, hairy, milk, nurse', 'Mammalia (mammals)'), ('feather(s)', 'Avialae (birds and their closest kin)'), ('backbone, spine, vertebrae, skeleton inside', 'Vertebrata (animals with a backbone)'), ('eight legs / 8 legs', 'Arachnida (arachnids)'), ('six legs / 6 legs', 'Insecta (insects)'), ('pouch', 'Marsupialia (marsupials)'), ('tentacle(s)', 'Cephalopoda (octopuses, squid and kin)')]:
    w('| %s | %s |' % (words, grp))
w('')
w('## Trait questions (habitat, flight, diet, legs, beak, size, time)')
w('')
w('Every genus has a line in `tools/traits-*.txt` with its habitat, flight, diet, legs, beak, rough weight, the time it lived, venom and eggs. These questions are answered from that line. They only work once the secret is a genus (they always are). Sizes and dates are rough estimates. Gold answers mean **Partly**, **About the same** or **Unknown**.')
w('')
w('| Ask about | Example words | Answer |')
w('|---|---|---|')
for a, b, c in [
    ('Water or land', 'aquatic, marine, lives in water, swims; land animal, terrestrial, lives on land; semi-aquatic, amphibious, water and land', 'Yes / No; semi-aquatic animals get **Partly** for aquatic or land questions'),
    ('Flying', 'can it fly, can it glide, is it a flyer / glider', 'gliders (flying squirrels, Draco...) are **No** for fly and **Yes** for glide'),
    ('Diet', 'carnivore, meat eater, predator, hunts, eats fish; herbivore, plant eater; omnivore; insectivore, eats insects; filter feeder; parasite, drinks blood; scavenger, detritivore', 'Yes if that is its main diet. "carnivore" means the diet; ask "carnivoran" for the group Carnivora'),
    ('Legs', 'legless / no legs, two legs, biped, four legs, quadruped, six legs, eight legs, many legs, any number, has legs', 'counts the legs or limbs it walks on (flippers and fins count as none)'),
    ('Beak', 'beak, bill', 'Yes / No'),
    ('Size', 'bigger / larger / heavier / taller / smaller / lighter than a person, child, baby, car, bus, truck, house, horse, cow, or any animal on the chart ("bigger than a mouse")', 'compares rough weights; within 15% is **About the same**; groups use the middle weight of their genera'),
    ('Time', 'Precambrian, Ediacaran, Cambrian, Ordovician, Silurian, Devonian, Carboniferous, Permian, Triassic, Jurassic, Cretaceous, Paleocene, Eocene, Oligocene, Miocene, Pliocene, Pleistocene / ice age, Holocene, Paleogene, Neogene, Quaternary, Paleozoic, Mesozoic / age of dinosaurs, Cenozoic', 'Yes if the time it lived overlaps that period ("was it alive during the Cambrian?")'),
    ('Venom', 'venom, venomous, sting, stinger', 'Yes / No'),
    ('Eggs', 'lays eggs, hatches from an egg; live birth, gives birth, born alive', 'Yes / No, or **Unknown** for animals where nobody knows'),
]:
    w('| %s | %s | %s |' % (a, b, c))
w('')
w('A question that is really a name (for example "short-beaked echidna" or "parrot-beaked dinosaur") is answered as a name, not as a trait.')
w('')
w('## Special words')
w('')
w('These have their own meaning instead of one group on the chart.')
w('')
w('| Word | Yes when |')
w('|---|---|')
for word, meaning in [('fish', 'it has a backbone but is not a four-limbed tetrapod (sharks, ray-finned fish, lobe-finned fish, lampreys, hagfish)'), ('reptile', 'it is in Reptilia but is not a bird (non-bird dinosaurs count; birds get a note)'), ('invertebrate', 'it is an animal without a backbone'), ('animal', 'it is in Animalia'), ('dinosaur', 'it is in Dinosauria (birds count, with a "birds are living dinosaurs" note)'), ('bird of prey', 'it is in Accipitriformes, Falconiformes, Strigiformes or Cathartiformes (hawks, eagles, falcons, owls, New World vultures)'), ('monkey', 'it is in Cercopithecidae, Atelidae or Cebidae (Old World and New World monkeys; apes do not count)'), ('ungulate / hoofed mammal / hoofed animal', 'it is an odd-toed ungulate (Perissodactyla) or an even-toed ungulate (Cetartiodactyla except whales), or in the extinct hoofed groups Litopterna, Notoungulata, Dinocerata or Mesonychia'), ('odd-toed ungulate', 'it is in Perissodactyla (horses, rhinos, tapirs)'), ('even-toed ungulate', 'it is in Cetartiodactyla but is not a whale (deer, cattle, pigs, camels, giraffes, hippos)')]:
    w('| %s | %s |' % (word, meaning))
w('')
w('## Shortcut words')
w('')
w('These everyday words go straight to one group.')
w('')
w('| Word | Group |')
w('|---|---|')
for k in sorted(WORDS):
    w('| %s | %s |' % (k, WORDS[k]))
w('')
w('## Words the game refuses (too vague)')
w('')
w('These cover several unrelated groups or a behaviour, so the game says it can\'t answer and **does not use a question**:')
w('')
w(', '.join(VAGUE) + '.')
w('')
w('## How names are matched')
w('')
w('Every entry on the chart answers to its **scientific name** and to the names below. When a name fits several entries, the game uses the most specific ones: a bigger group is ignored if a smaller entry inside it matches at least as well. If no name below matches, it tries a looser match on the search words (all the words must appear), and if that fails too, it can\'t answer.')
w('')
w('**English forms of scientific names** also work for every entry: chordate = Chordata, vertebrate = Vertebrata, arthropod = Arthropoda, mammal = Mammalia, amphibian = Amphibia, felid = Felidae, hominid = Hominidae, primate = Primates, panther = Panthera, and so on.')
w('')
w('Strength of each name: **whole description** (the box\'s subtitle, e.g. "octopuses") is strongest, then **hand-listed common names** (from `tools/common-names.json`), then **one item of a list** (e.g. "nautilus" in "octopuses, squid & nautilus").')
w('')
w('Names are shown in their singular form; plurals work too.')
w('')

idx = {i: n for i, n in enumerate(D)}
def path(i):
    a = []; p = D[i][1]
    while p >= 0: a.append(p); p = D[p][1]
    return a
gen = [(i, n) for i, n in enumerate(D) if n[3] == 'genus']
grp = [(i, n) for i, n in enumerate(D) if n[3] != 'genus']

def names_line(n):
    ph = phrases(n[2], [e for e in n[6].split('|') if e])
    tn = norm(n[0])
    ex = {norm(e) for e in n[6].split('|') if e}
    strong = [p for p, v in sorted(ph.items(), key=lambda kv: (-kv[1], kv[0])) if p != tn and v >= 90 and (' and ' not in p or p in ex)]
    shown = sorted(dict.fromkeys(DISPLAY.get(p, p) for p in strong))
    return ', '.join(shown) if shown else '(scientific name only)'

w('## Genera you can guess (%d)' % len(gen))
w('')
w('Guessing any of these names wins when that genus is the secret. "Is it a [name]?" works the same way. A dagger (\u2020) marks extinct genera.')
w('')
w('| Genus | Accepted names besides the scientific name |')
w('|---|---|')
for i, n in sorted(gen, key=lambda x: x[1][0].lower()):
    w('| %s%s | %s |' % ('\u2020 ' if n[4] else '', n[0], names_line(n)))
w('')
w('## Groups you can ask about (%d)' % len(grp))
w('')
w('Ask "Is it a [name]?" or "Is it in [name]?" with the scientific name or any name listed.')
w('')
w('| Group | Rank | Names besides the scientific name |')
w('|---|---|---|')
for i, n in sorted(grp, key=lambda x: x[1][0].lower()):
    w('| %s%s | %s | %s |' % ('\u2020 ' if n[4] else '', n[0], n[3] or 'root', names_line(n)))
w('')
io.open(ROOT + r'\docs\twenty-questions-words.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
print('written', len(L), 'lines;', len(gen), 'genera;', len(grp), 'groups')
