const fs = require("fs");
let src = fs.readFileSync("canon65.js","utf8");
src = src.replace("else if (mode === 'canon-slice65') modeCanonSlice65(args);",
  "else if (mode === 'canon-slice65') modeCanonSlice65(args);\nelse if (mode === 'canon-spot65t2') modeSpotCheck65T2(args);\nelse if (mode === 'canon-det65t2') modeDetSpot65T2(args);");
src += "\n" + fs.readFileSync("spot2_section.js","utf8") + "\n" + fs.readFileSync("det_section.js","utf8");
fs.writeFileSync("canon65t2.js", src);
console.log("written", src.length);
