// split-parts.js <in.jsonl> <prefix> <N> : contiguous line-boundary parts, reassembly check
const fs = require("fs");
const [inp, prefix, Ns] = process.argv.slice(2);
const lines = fs.readFileSync(inp, "utf8").split("\n").filter(s => s.trim());
const N = +Ns;
const per = Math.ceil(lines.length / N);
const parts = [];
for (let i = 0; i < lines.length; i += per) parts.push(lines.slice(i, i + per));
parts.forEach((p, i) => fs.writeFileSync(`${prefix}-part${i + 1}.jsonl`, p.join("\n") + "\n"));
const re = parts.map((_, i) => fs.readFileSync(`${prefix}-part${i + 1}.jsonl`, "utf8")).join("");
console.log(JSON.stringify({
  lines: lines.length, parts: parts.map(p => p.length),
  reassembleIdentical: re === fs.readFileSync(inp, "utf8"),
  sizes: parts.map((_, i) => fs.statSync(`${prefix}-part${i + 1}.jsonl`).size),
}));
