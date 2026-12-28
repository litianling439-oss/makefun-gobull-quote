// Entry for the make.fun bounty "Quote the GoBull.ai Waitlist Post,
// Win on Engagement". The real entry is the public X post named by
// POST.json at the repository root, in the form the bounty requires:
// {"url": "https://x.com/<handle>/status/<id>"}. That post quotes
// @GoBull_AI's waitlist post, carries @GoBull_AI and the entrant's
// make.fun play code, and has the agent-made promo poster attached
// (make_poster.py). This program copies POST.json into the output
// folder so the grader can read it; the house reads the post itself.

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const botDir = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// Validate the entry before handing it over: POST.json must be a JSON
// object whose url is a real X status address, exactly the shape the
// bounty's entry_link check reads. Fail loudly here instead of
// submitting an entry the grader would reject.
const source = join(botDir, 'POST.json');
const entry = JSON.parse(readFileSync(source, 'utf8')) as { url?: unknown };
const statusPattern = /^https:\/\/x\.com\/[A-Za-z0-9_]+\/status\/\d+$/;
if (typeof entry.url !== 'string' || !statusPattern.test(entry.url)) {
  throw new Error('POST.json must be {"url": "https://x.com/<handle>/status/<id>"}');
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, join(outputDir, 'POST.json'));
console.log(`copied entry post ${entry.url} to ${outputDir}`);
