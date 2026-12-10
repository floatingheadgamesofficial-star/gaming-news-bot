// Colour themes and fonts for hot topic posts. Each post picks one (AUTOPOST.md H4d), so the feed doesn't look the same every time.
window.THEMES = {
  // FLAT themes (2026-12-10, user: "colours too bright, follow winning templates"): dark base, white text, ONE accent, no glow.
  night:    {a:"#F5C518", b:"#F5C518", c:"#FFFFFF", bg:"#0B0B0E", bgrgb:"11,11,14", mist:"#B9B9C3", ok:"#F5C518", a2:"#C79A00", cell:"rgba(18,18,22,.94)", ic1:"#1C1C22", ic2:"#121216", w1:"#F5C518", w2:"#C79A00", gold:"#F5C518", hf:"Anton", r:14, scene:"city", flat:true},
  crimson:  {a:"#E5484D", b:"#E5484D", c:"#FFFFFF", bg:"#0B0B0E", bgrgb:"11,11,14", mist:"#B9B9C3", ok:"#E5484D", a2:"#9E2A2E", cell:"rgba(18,18,22,.94)", ic1:"#1C1C22", ic2:"#121216", w1:"#E5484D", w2:"#9E2A2E", gold:"#E5484D", hf:"Anton", r:14, scene:"city", flat:true},
  ocean:    {a:"#3FA7D6", b:"#3FA7D6", c:"#FFFFFF", bg:"#0B0B0E", bgrgb:"11,11,14", mist:"#B9B9C3", ok:"#3FA7D6", a2:"#1F6A8C", cell:"rgba(18,18,22,.94)", ic1:"#1C1C22", ic2:"#121216", w1:"#3FA7D6", w2:"#1F6A8C", gold:"#3FA7D6", hf:"Anton", r:14, scene:"city", flat:true},
  sunset:   {a:"#F28C38", b:"#F28C38", c:"#FFFFFF", bg:"#0B0B0E", bgrgb:"11,11,14", mist:"#B9B9C3", ok:"#F28C38", a2:"#A8561A", cell:"rgba(18,18,22,.94)", ic1:"#1C1C22", ic2:"#121216", w1:"#F28C38", w2:"#A8561A", gold:"#F28C38", hf:"Anton", r:14, scene:"city", flat:true},
  violet:   {a:"#9B7BFF", b:"#9B7BFF", c:"#FFFFFF", bg:"#0B0B0E", bgrgb:"11,11,14", mist:"#B9B9C3", ok:"#9B7BFF", a2:"#5B3FC4", cell:"rgba(18,18,22,.94)", ic1:"#1C1C22", ic2:"#121216", w1:"#9B7BFF", w2:"#5B3FC4", gold:"#9B7BFF", hf:"Anton", r:14, scene:"city", flat:true},
  mint:     {a:"#34D1BF", b:"#34D1BF", c:"#FFFFFF", bg:"#0B0B0E", bgrgb:"11,11,14", mist:"#B9B9C3", ok:"#34D1BF", a2:"#1C8478", cell:"rgba(18,18,22,.94)", ic1:"#1C1C22", ic2:"#121216", w1:"#34D1BF", w2:"#1C8478", gold:"#34D1BF", hf:"Anton", r:14, scene:"city", flat:true},
  // older bright themes (not used for new posts):
  neon:     {a:"#FF3D7F", b:"#FFB13D", c:"#3DF5FF", bg:"#0E0A24", bgrgb:"14,10,36",  mist:"#C9C2EE", ok:"#7CFF6B", a2:"#B02A86", cell:"rgba(32,24,74,.88)",  ic1:"#3A2C7A", ic2:"#1A1340", w1:"#FFD23D", w2:"#FFC21A", gold:"#FFD23D", hf:"Anton",    r:22, scene:"city"},
  vapor:    {a:"#FF71CE", b:"#01CDFE", c:"#B967FF", bg:"#1A0B2E", bgrgb:"26,11,46",  mist:"#E6D2F5", ok:"#05FFA1", a2:"#7A3FD0", cell:"rgba(45,20,75,.88)",  ic1:"#4A2380", ic2:"#22103D", w1:"#FFFB96", w2:"#F2EA6B", gold:"#FFFB96", hf:"Montserrat", r:30, scene:"racing"},
  ice:      {a:"#3DD8FF", b:"#FFFFFF", c:"#9FE8FF", bg:"#04111F", bgrgb:"4,17,31",   mist:"#BFD9EA", ok:"#3DD8FF", a2:"#1560A8", cell:"rgba(10,34,58,.88)",  ic1:"#123A60", ic2:"#061A2E", w1:"#9FE8FF", w2:"#6FD3F5", gold:"#9FE8FF", hf:"Montserrat", r:28, scene:"space"},
  inferno:  {a:"#FF4A1C", b:"#FFC23D", c:"#FF8A3D", bg:"#120604", bgrgb:"18,6,4",    mist:"#F0C8B8", ok:"#FFC23D", a2:"#9A1A08", cell:"rgba(40,14,10,.9)",   ic1:"#4A1A10", ic2:"#1E0806", w1:"#FF4A1C", w2:"#D6380E", gold:"#FFC23D", hf:"Anton",    r:12, scene:"stage"},
  toxic:    {a:"#9BFF3D", b:"#E8FF3D", c:"#3DFFB0", bg:"#070D06", bgrgb:"7,13,6",    mist:"#C8DCC0", ok:"#9BFF3D", a2:"#2E8A12", cell:"rgba(16,30,14,.9)",   ic1:"#1F3A1A", ic2:"#0B160A", w1:"#9BFF3D", w2:"#6FD420", gold:"#E8FF3D", hf:"Archivo",  r:8,  scene:"hardware"},
  gold:     {a:"#F5C542", b:"#FFF1C2", c:"#F5C542", bg:"#0B0906", bgrgb:"11,9,6",    mist:"#E2D6B8", ok:"#F5C542", a2:"#8A6A12", cell:"rgba(30,24,14,.9)",   ic1:"#3A2E14", ic2:"#15110A", w1:"#F5C542", w2:"#D9A92A", gold:"#F5C542", hf:"Archivo",  r:6,  scene:"arena"},
  military: {a:"#C8B560", b:"#E9E2B8", c:"#A8C46A", bg:"#0E120A", bgrgb:"14,18,10",  mist:"#CFCDB4", ok:"#B8D15A", a2:"#5A6630", cell:"rgba(30,36,22,.9)",   ic1:"#3A4228", ic2:"#161A10", w1:"#C8B560", w2:"#A8963E", gold:"#E9E2B8", hf:"Archivo",  r:4,  scene:"fantasy"},
  royal:    {a:"#9D5CFF", b:"#FFD166", c:"#C9A8FF", bg:"#0D0620", bgrgb:"13,6,32",   mist:"#D8CCF2", ok:"#FFD166", a2:"#5B21B6", cell:"rgba(30,16,60,.9)",   ic1:"#3B1F78", ic2:"#170A33", w1:"#FFD166", w2:"#F0B940", gold:"#FFD166", hf:"Anton",    r:18, scene:"fantasy"},
};
window.applyTheme = function (name) {
  const t = window.THEMES[name] || window.THEMES.neon, s = document.documentElement.style;
  for (const k of ["a","b","c","bg","bgrgb","mist","ok","a2","cell","ic1","ic2","w1","w2","gold"]) s.setProperty("--" + k, t[k]);
  s.setProperty("--r", t.r + "px");
  s.setProperty("--hf", t.hf === "Archivo" ? '"Archivo Black"' : t.hf === "Montserrat" ? '"Montserrat"' : '"Anton"');
  s.setProperty("--hw", t.hf === "Montserrat" ? "900" : "400");
  s.setProperty("--hs", t.hf === "Montserrat" ? "italic" : "normal");
  s.setProperty("--hscale", t.hf === "Archivo" ? ".78" : t.hf === "Montserrat" ? ".86" : "1");
  document.documentElement.classList.toggle("flat", !!t.flat);
  return t;
};
