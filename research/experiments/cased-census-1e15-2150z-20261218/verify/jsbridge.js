// JS bridge: call census15.js Pell solvers and print solutions as JSON.
// Usage: node jsbridge.js m1 <s> <ymax> | m4 <s> <ymax> | m1many <s1,s2,...> <ymax>
const c = require(__dirname + "/../scripts/census15.js");
const mode = process.argv[2];
const s = Number(process.argv[3]);
const ymax = Number(process.argv[4]);
if (mode === "m1" || mode === "m4") {
  const sols = mode === "m1" ? c.pellM1(s, ymax) : c.pellM4(s, ymax);
  console.log(JSON.stringify(sols.map(([x, y]) => [Number(x), Number(y)])));
} else if (mode === "m1many") {
  const out = {};
  for (const sv of process.argv[3].split(",")) {
    out[sv] = c.pellM1(Number(sv), ymax).map(([x, y]) => [Number(x), Number(y)]);
  }
  console.log(JSON.stringify(out));
} else if (mode === "m4many") {
  const out = {};
  for (const sv of process.argv[3].split(",")) {
    out[sv] = c.pellM4(Number(sv), ymax).map(([x, y]) => [Number(x), Number(y)]);
  }
  console.log(JSON.stringify(out));
} else throw new Error("mode?");
