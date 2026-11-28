"""Reproducible original mono PCM cues. No sampled or copyrighted recordings.
Run from any directory; outputs into this mod's shared root Sounds and versioned 1.6/Defs.
"""
import math, random, struct, wave
from pathlib import Path
root = Path(__file__).resolve().parents[1]
out = root / 'Sounds/JJK/Combat'
out.mkdir(parents=True, exist_ok=True)
rate = 22050
# Name, duration, starting/ending frequency, noise blend, decay.
cues = [
 ('Energy', .32, 450, 130, .16, 4), ('Speech', .32, 165, 105, .05, 3),
 ('Nails', .18, 1700, 600, .42, 8), ('Fire', .52, 180, 60, .70, 3),
 ('Ice', .48, 1400, 2300, .13, 5), ('Healing', .65, 510, 760, .01, 2),
 ('Slash', .23, 900, 180, .62, 5), ('Spirit', .65, 130, 270, .12, 3),
 ('Puppet', .38, 110, 60, .40, 6), ('DomainOpen', 1.05, 95, 260, .16, 2),
 ('DomainEnd', .60, 330, 55, .45, 4), ('Warning', .44, 720, 720, .0, 2),
 ('Impact', .38, 130, 45, .63, 7),
]
xml = ['<?xml version="1.0" encoding="utf-8"?>', '<Defs>']
for index, (name, duration, start, end, noise, decay) in enumerate(cues):
 rng = random.Random(917 + index); samples = []; phase = 0.; low = 0.
 for i in range(round(rate * duration)):
  t = i / rate; u = t / duration
  phase += 2 * math.pi * (start + (end-start)*u) / rate
  raw = rng.uniform(-1, 1); low += .15 * (raw-low)
  tone = .72*math.sin(phase) + .20*math.sin(phase*1.5) + .08*math.sin(phase*3)
  env = min(1, t/.008) * math.exp(-decay*u) * min(1,(duration-t)/.03)
  if name == 'Warning': env *= 1 if u < .32 or .50 < u < .82 else 0
  if name == 'Speech': tone *= .65+.35*math.sin(2*math.pi*32*t)
  sample = env * ((1-noise)*tone + noise*(raw*.65+low*.35))
  samples.append(sample)
 peak = max(abs(s) for s in samples)
 with wave.open(str(out / (name+'.wav')), 'wb') as f:
  f.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
  f.writeframes(b''.join(struct.pack('<h', round(s/peak*.65*32767)) for s in samples))
 xml += [f'''  <SoundDef><defName>JJK_Cue_{name}</defName><context>MapOnly</context><maxSimultaneous>3</maxSimultaneous>
    <subSounds><li><grains><li Class="AudioGrain_Clip"><clipPath>JJK/Combat/{name}</clipPath></li></grains>
      <volumeRange>24~28</volumeRange><pitchRange>0.97~1.03</pitchRange><distRange>0~35</distRange></li></subSounds>
  </SoundDef>''']
xml.append('</Defs>')
defs = root / '1.6/Defs/SoundDefs'; defs.mkdir(parents=True, exist_ok=True)
(defs / 'CombatSounds.xml').write_text('\n'.join(xml)+'\n', encoding='utf-8')
print(f'Wrote {len(cues)} original cues and their SoundDefs.')
