#!/usr/bin/env node
'use strict';

/**
 * Installer for the write-right skill.
 *
 *   npx write-right-skill              install for every project (~/.claude)
 *   npx write-right-skill --project    install for this project only (./.claude)
 *   npx write-right-skill --dry-run    show what would happen, change nothing
 *   npx write-right-skill --uninstall  remove the skill and the agent
 *
 * No dependencies. Node built-ins only.
 */

const fs = require('fs');
const path = require('path');
const os = require('os');
const { execFileSync } = require('child_process');

const SRC = path.resolve(__dirname, '..');
const SKILL_NAME = 'write-right-skill';
const AGENT_NAME = 'write-right-drafter';
const SKILL_FILES = ['SKILL.md', 'references', 'scripts', 'voice'];

const args = process.argv.slice(2);
const has = (f) => args.includes(f);
const opts = {
  project: has('--project') || has('-p'),
  dryRun: has('--dry-run') || has('-n'),
  force: has('--force') || has('-f'),
  uninstall: has('--uninstall'),
  help: has('--help') || has('-h'),
};

const c = process.stdout.isTTY
  ? { d: '\x1b[2m', b: '\x1b[1m', g: '\x1b[32m', y: '\x1b[33m', r: '\x1b[31m', x: '\x1b[0m' }
  : { d: '', b: '', g: '', y: '', r: '', x: '' };

const log = (m) => console.log(m);
const step = (m) => log(`${c.g}ok${c.x} ${m}`);
const warn = (m) => log(`${c.y} !${c.x} ${m}`);
const plan = (m) => log(`${c.d}would${c.x} ${m}`);
const fail = (m) => { console.error(`${c.r} x${c.x} ${m}`); process.exit(1); };

function help() {
  log(`
${c.b}write-right-skill${c.x}  install the writing skill for Claude Code

${c.b}Usage${c.x}
  npx write-right-skill [options]

${c.b}Options${c.x}
  -p, --project    Install into ./.claude (this project only).
                   Default is ~/.claude (every project).
  -n, --dry-run    Print what would change. Write nothing.
  -f, --force      Overwrite an existing install without asking.
      --uninstall  Remove the skill and the agent.
  -h, --help       Show this.

${c.b}After installing${c.x}
  Ask Claude Code to write something that gets published and the skill loads on
  its own. Or type /write-right-skill.

  Fill in voice/style-dna.md and voice/voice-samples.md to make it write in your
  voice. Templates for both are in that folder.
`);
}

function copyRecursive(from, to) {
  const stat = fs.statSync(from);
  if (stat.isDirectory()) {
    fs.mkdirSync(to, { recursive: true });
    for (const name of fs.readdirSync(from)) {
      if (name === '__pycache__' || name === '.DS_Store') continue;
      copyRecursive(path.join(from, name), path.join(to, name));
    }
  } else {
    fs.mkdirSync(path.dirname(to), { recursive: true });
    fs.copyFileSync(from, to);
    fs.chmodSync(to, stat.mode);
  }
}

function claudeDir() {
  return opts.project
    ? path.join(process.cwd(), '.claude')
    : path.join(os.homedir(), '.claude');
}

function checkPython() {
  try {
    const v = execFileSync('python3', ['--version'], { encoding: 'utf8' }).trim();
    step(`found ${v}`);
    return true;
  } catch (e) {
    warn('python3 was not found on your PATH.');
    warn('The skill still installs, but scripts/lint.py cannot run without it.');
    return false;
  }
}

function installSkill() {
  const dest = path.join(claudeDir(), 'skills', SKILL_NAME);

  if (fs.existsSync(dest) && !opts.force && !opts.dryRun) {
    warn(`${dest} already exists. Its skill files are being replaced.`);
    warn('Your voice/style-dna.md and voice/voice-samples.md are left alone.');
  }

  for (const item of SKILL_FILES) {
    const from = path.join(SRC, item);
    if (!fs.existsSync(from)) fail(`missing source file: ${from}`);
    const to = path.join(dest, item);

    if (opts.dryRun) { plan(`copy ${item} to ${to}`); continue; }

    if (item === 'voice') {
      // Never overwrite a voice profile the user wrote.
      fs.mkdirSync(to, { recursive: true });
      for (const name of fs.readdirSync(from)) {
        const target = path.join(to, name);
        if (fs.existsSync(target) && !name.endsWith('.template.md')) continue;
        fs.copyFileSync(path.join(from, name), target);
      }
      continue;
    }

    if (fs.existsSync(to) && fs.statSync(to).isDirectory()) {
      fs.rmSync(to, { recursive: true, force: true });
    }
    copyRecursive(from, to);
  }

  if (!opts.dryRun) step(`skill installed at ${dest}`);
  return dest;
}

function installAgent() {
  const dest = path.join(claudeDir(), 'agents', `${AGENT_NAME}.md`);
  if (opts.dryRun) { plan(`copy AGENT.md to ${dest}`); return dest; }
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.copyFileSync(path.join(SRC, 'AGENT.md'), dest);
  step(`agent installed at ${dest}`);
  return dest;
}

function uninstall() {
  const skill = path.join(claudeDir(), 'skills', SKILL_NAME);
  const agent = path.join(claudeDir(), 'agents', `${AGENT_NAME}.md`);

  for (const target of [skill, agent]) {
    if (!fs.existsSync(target)) { warn(`nothing at ${target}`); continue; }
    if (opts.dryRun) { plan(`remove ${target}`); continue; }
    fs.rmSync(target, { recursive: true, force: true });
    step(`removed ${target}`);
  }
  warn('A voice profile inside the skill folder is removed with it. Copy it out first.');
}

function main() {
  if (opts.help) return help();

  log(`\n${c.b}write-right-skill${c.x} ${c.d}v${require('../package.json').version}${c.x}`);
  if (opts.dryRun) log(`${c.y}dry run, nothing will be written${c.x}`);
  log('');

  if (opts.uninstall) { uninstall(); log(''); return; }

  checkPython();
  const dest = installSkill();
  installAgent();

  log(`
${c.b}Done.${c.x}

Ask Claude Code to write a blog post, a landing page or an email and the skill
loads on its own. Or type ${c.b}/write-right-skill${c.x}.

${c.b}Make it sound like you${c.x}
  ${path.join(dest, 'voice', 'style-dna.template.md')}
  ${path.join(dest, 'voice', 'voice-samples.template.md')}

  Fill both in, drop the .template from the name, and the drafter writes in your
  voice instead of a plain one.

${c.b}Check any text yourself${c.x}
  python3 ${path.join(dest, 'scripts', 'lint.py')} FILE --lang en --profile blog
`);
}

try {
  main();
} catch (err) {
  fail(err && err.stack ? err.stack : String(err));
}
