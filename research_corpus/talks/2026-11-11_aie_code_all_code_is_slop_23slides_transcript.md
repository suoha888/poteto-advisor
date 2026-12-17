# all code is slop: an interactive guide to the poteto pyramid

- **Source**: https://artesano.build/all-code-is-slop
- **Published**: None

- Glossary-proofread: normalized ASR product/project terms (`Grok Bot`, `pstack`, `gstack`, `Dr. Eggbot`, `SOUL.md`)

---

AI Engineer Code Summit · San Francisco · 11 Nov 2026

# all code is slop

a guide to the talk by poteto (Lauren Tan)

She opens by asking who has ever looked at someone else’s code and thought “that’s all slop”. Her promise is that you can turn that slop into gold. Agents let anyone produce at volume, so the job now is to keep quality up while output multiplies, and you get there by building trust into the agent’s environment. This guide walks through how, one layer at a time.

1. ## volume stopped being rare

   Before agents, nobody cared much about volume except for outliers. Her previous company called them coding machines: people like Bret Taylor, who famously rewrote Google Maps in a weekend. With agents, anyone can be one.

   talk · audio
2. ## the job is quality at volume

   “The meta of being a software engineer”, as she puts it, is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity.

   talk · audio
3. ## it comes down to trust

   “Not blind trust, but investing in your agent’s environment, so you can trust that your agents are going to do the right thing.”

   talk · audio, lightly cleaned

**3 → 300**:   pull requests waiting for review when she gets to work, 2024 versus today

**3,000**:   pull requests she says she shipped to production last month

**6 months**:   how long it took her to get there

talk · audio Figures as spoken on the livestream. None are independently checked.

how to read this guide

* talk On her slides or in the audio. Tap a slide number to see the photo.
* her writing Added from her posts and her pstack repo, with links.
* synthesis This guide’s own reading or illustration. Treat it as commentary.

Switch to **talk only** at the top to hide everything that is not from the talk.

Pick a layer. Arrow keys move between them.

layer 1 of 5 · widest · deterministic

### codebase

good api design, architecture, refactoring

code is memory talk ·

Agents produce output from their input, and your codebase is one of the largest inputs they get. Every workaround, anti-pattern, deprecated call and piece of tech debt in it looks like the established pattern, so the next agent copies it. talk · audio

She compares the codebase to a garden. Code used to arrive a few pull requests at a time. Now every engineer is a team of hundreds or even thousands of agents, and code arrives so fast it feels like a continuous stream, almost a living thing. The constraints and guardrails you set are the concrete foundations the new code grows around, and the engineer’s work starts to look like gardening. Bad patterns are the weeds and pests: they spread everywhere before you know it. So keep the codebase as pristine as you can, so that agents are always copying the good stuff. talk · audio

#### what she does here

build a framework that narrows the choices

Dune is a client framework the team built for Grok Bot to put this idea, which she calls organic architecture, into practice. She says it is not that interesting technically: think of it as something like Next.js for Electron apps. The app framework owns navigation, rendering and IPC. What matters is the constraints in it, which encode lessons the team learned building desktop apps. The slide lists three: **one folder per feature**, **strict import bans**, and **no comments in code**. talk · + audio

In an October post she gives the reason: use libraries and frameworks that “reduce the architectural search space”, or write your own, “like we did for grok bot”. her writing · X, 12 Oct 2026


design APIs that do not need nuance

One lesson built into Dune: anything that requires nuance to use well often leads to slop. Her classic example is `useEffect` in React. It has its uses but is often misused, and people joke that you need a PhD to use it. Agents are not good at using it, so the team banned it in product code. It is only allowed in a few places inside Dune’s own APIs. She says the problem is now categorically eliminated and nobody has to catch it in code review again. talk · + audio

The slide’s subtitle reads “just design … APIs”. One word is hidden behind her in the photo. This guide reads it as “better”.


let the directory structure carry context

At Cursor, an Electron app, agents often imported main-thread code into the render thread, which caused long tasks and jank. In Grok Bot and other Dune apps the two live in top-level directories literally named `electron-renderer` and `electron-main`, and imports between them are banned by a dependency-graph analyzer and lint rules. Simple to set up, and one less thing to think about in review. talk · + audio

The exhibit below is this slide.


refactor until the mistake cannot be written

Her ordering for any correction, “in order of value”, starts with: “categorically eliminate the problem through better architecture or choice of data structures”. her writing · X, 16 Aug 2026

Her `/correct` skill spells out what that means: give each piece of state one owner and each task one supported way, hide internals so the wrong import fails, replace hand-synced lists with one source of truth, and delete old ways and dead code an agent would copy. her writing · pstack /correct

directory structure is a form of context
talk ·

Dune

electron-renderer/

features/
client/
primitives/

electron-main/

startup/
notifications/
update/

tibo.dog (side project)

`src/sim/tick.hot.ts`

runs every tick
no allocations

synthesis My reading: `tick` and `.hot` in the file name carry those two constraints, so an agent meets them before it reads a line.

```
electron-renderer/features/inbox/view.tsx
✕ import { notify } from "electron-main/notifications"
  Renderer code cannot import from electron-main.
  Ask for it over IPC through the app framework.
```

synthesis The ban is hers. The file name and error text are illustrations, since her real rule was not shown.

layer 2 of 5 · deterministic

### static analysis

lints, types, compilers, tests, ci

lint against it or categorically eliminate the problem talk ·

Whenever you correct your agent, ask how to make that correction a deterministic check, instead of adding one more line to your rules or AGENTS.md. A check in code is far more reproducible, which is why you can trust it more. Used with the codebase layer, it constrains what agents can do and pushes them to the right thing by default. talk · audio

#### what she does here

turn every correction into a check

The team’s general principle: each time they correct an agent, it becomes a deterministic check, or they work out how to eliminate the problem through better API design or architecture. Do that enough times and there is less to look for in review. At some point there is nothing left to review, and agents can merge most of their own pull requests. talk · audio


write lint errors that name the real fix

Grok Bot and Dune have lint rules that give “good and very helpful error messages”, telling the agent to fix the root cause instead of patching around it. talk · audio

Her `/correct` skill asks for the same thing: a lint or CI check “whose error names the file, type, or function to use instead”. her writing · pstack /correct


ban comments, the escape hatch

The team bans 99% of comments. Her reasons: they go stale easily, people rarely read them, and they give an agent a way to justify not doing the right thing because it is hard. Worst, they are not enforceable. A note telling the next agent not to do something never becomes something you can trust. talk · audio +

She wrote the same three points down: comments “go stale very quickly and confuse agents and people”, are “often used by agents to explain workarounds that would’ve been better off actually fixing the code instead”, and “are not enforceable and waste your agents’ tokens”. Her `/no-comments` skill removes them and offers to encode any real constraint as a type, test or lint. her writing · X, 14 Oct 2026 · pstack /no-comments


stop agents from writing unsolicited markdown

Agents use markdown, meaning documentation, code comments, rules and skills, as a place to write down their justification for not doing the right thing. Or they over-rotate on one small correction and record it as a hard rule that can never be broken. talk · + audio


stop the bleeding first, then clean up

Her closing advice: start with a lint rule that prevents new occurrences of an anti-pattern, then clean up the old ones. talk · audio

In `/correct`: if a pattern is already common, fail only when a change adds more. her writing · pstack /correct

quick fixes considered harmful
talk · + audio

An example from Cursor. Agents reached for imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) to patch over a clash between VS Code’s imperative style and React’s declarative style. Step through what happened next.

Timers created and destroyed that fast cause a lot of major garbage collection, which causes lag and jank. She says the architecture clash made both the client and the agents perform worse. The comments were the worst part: each one explained why the shortcut was justified, which made it easy to copy. Before they knew it, timers were everywhere and the app’s performance suffered. talk · audio

```
features/list/row.tsx
✕ setTimeout(() => release(id), 0)
  Timers are banned in product code.
  A timer here hides an ordering bug. Fix what releases too early.
```

synthesis Illustration only. The talk says the rules exist and that their messages point at the root cause. It does not show their text.




whenever you correct your agent
talk ·

The slide’s axis label is not legible in the photo. From what she says over it, this counts the team’s deterministic checks, from 7 in July to 167 by November. Dates are read off a skewed photo and are approximate.

layer 3 of 5

### verification

formal, runtime

verification is the most important step talk ·

Verification is how her team makes agents more autonomous and raises its own confidence in their work. It finds bugs, checks the properties and invariants you want to hold, and shows whether the agent understood your intent. Code review has shrunk with it, to looking at verification artifacts: videos, screenshots, diagrams and formal verification. talk · audio

#### four kinds she showed

runtime verification

“A fancy way of saying”: give the agent a way to run the code itself and use the debugging tools people use, such as the Chrome DevTools Protocol. Their runtime verification skills contain a **feature map**, a site map of every feature from the user’s point of view. It gives you and the agent a shared vocabulary, so it does not have to guess what “the thingy in the left sidebar” means. The skills also ship custom CLIs, so agents reuse the same driver every time, which cuts token use and can itself be tested. talk · + audio

Her guide to pstack opens: “The most critical skill to have in your toolbox is a high quality verification skill.” The generated skill has Launch, Doctor, Drive, Evidence and Cleanup sections plus the feature map. her writing · pstack guide, part 1 (read via a mirror) · /create-verification-skill


formal verification

A recent addition for her team. The slide sums up the two tools in a line each. TLA+: “Model a state machine. Check that its rules hold.” Lean: “Write proofs about code. Check every logical step.” The exhibit below shows what they use each for. talk · + audio

Her own caveat: they are still experimenting. It looks very promising and has already found quite a few bugs, but it is not a silver bullet. It is one more tool, one more layer. talk · audio

From the skill she points to: “A test checks the cases that someone thought to write. Formal verification checks every case in a stated scope.” And: “A check that you have never seen fail proves nothing.” her writing · /create-formal-verification-skill


property-based testing for the UI

They have started using Bombadil for property-based testing of the UI. It has already caught a few UI bugs. talk · + audio

Bombadil describes itself as “property-based testing for web and terminal UIs, autonomously exploring and validating correctness properties”. It is built by Antithesis, not by her. external · antithesishq/bombadil


statecharts you can review

Formal verification also helps you reason about how the product should behave and whether the agent understood your goals. Her `/statechart` skill draws state machines from the user’s point of view, which she finds much easier to review next to the videos and screenshots. talk · + audio

The skill checks a TLA+ model, draws what the user sees as a statechart, marks each state that breaks a rule, and gives the shortest path to it. her writing · pstack /statechart

feature map
talk ·

Three questions the map answers for every feature. Pick one.




formal verification
talk · + audio

**TLA+ model**
model state machines and check that all states are correctly handled
**her team uses it for** model checking major user flows, such as notifications across multiple devices and platforms

**Lean proof**
check implementation for bugs
**her team uses it for** proving certain algorithms. They wrote their own virtualization library and use Lean to check that it has no flickering or jittering problems

her writing · /create-formal-verification-skill Her skill makes TLA+ the default when the question is whether events can happen in a bad order, and asks for every result to be read with `/statechart`.




where the tokens go
talk · + audio

She quotes Cindy Sridharan, who six months earlier could not trust her agents because subtle bugs kept getting merged. What was missing was a verification process. Now about 70% of Sridharan’s daily tokens go to verification. “That tracks with what I see as well”: most of her own token use goes there too.

**70%** verifying patches
**~20–30%** creating them

external · Cindy Sridharan on X, 6 Nov 2026 (read via a mirror) Her words: “70% of my daily token spend goes into verifying patches, and only ~20-30% into creating them.”

None of these techniques are new, she says. They are good software engineering tools that used to be too expensive to understand, write or maintain. Agents cut that cost, and she calls the result a golden age of software testing and verification. talk · audio

layer 4 of 5

### prose

rules, skills, AGENTS.md

a little bit of prose, for things that require judgment talk · audio

Prose comes late and stays small. Rules, skills and AGENTS.md are for what no tool can decide. The reason it sits this low is in the layers above: text is not enforceable, and agents treat markdown as a place to write down why they did not do the right thing. talk · audio +

what her own writing adds

“forget rules and skills. you can add those later.” her writing · X, 12 Oct 2026 (full text read via a mirror)

“Write docs or agent rules last, only for judgment calls. Nothing fails when an agent skips them.” She also keeps a table in the agent instruction file that pairs each rule with what enforces it, and drops a rule once its mistake cannot happen. her writing · pstack /correct

“If the fix is structural, only use the structural fix. The instruction is the symptom.” her writing · pstack principle

a rule, and what enforces it
synthesis

Seven lines you might find in an AGENTS.md, written by this guide from her examples. Reveal where each one belongs. The table shape is hers, from `/correct`.

“Never import electron-main code from the renderer.”

move up: codebase + static analysis Two top-level directories and an import ban that a dependency-graph analyzer enforces. Then delete the line.


“Avoid useEffect in product code.”

move up: codebase Ban it in product code and allow it only inside the framework’s own APIs. Then the rule cannot be broken, so it does not need writing down.


“Don’t use setTimeout to fix rendering glitches.”

move up: static analysis A lint rule whose error points the agent at the root cause.


“Don’t leave comments that explain a workaround.”

move up: static analysis Ban comments in code and enforce it. If a comment guards a real constraint, encode that constraint as a type, test or lint.


“Run the app and attach evidence before calling a UI change done.”

move up: verification Make it something the agent can do, not something it is told: a verification skill with a feature map and a CLI.


“Ship fewer polished features over more rough ones.”

stays prose A judgment call. No check can decide it. The wording is from her pstack principle “experience first”.


“Carry on without asking, except before anything irreversible.”

stays prose Also judgment. Adapted from her pstack principle “never block on the human”.

layer 5 of 5 · the tip

### human review

the smallest layer, and the last

most product code no longer needs deep human review talk · audio

Human review is the point of the pyramid. With the layers above in place, she says pull requests tend to be good by default, and agents merge most of their own. What people still look at has changed: verification artifacts, not line-by-line diffs. talk · + audio

what her own writing adds

She still reads code. “i still look at the code! i review what my agents land, and also what other engineers on my team are merging and i try to be observant about where the code smells are. then i either refactor the code to eliminate the problem entirely or i add lints to prevent it from happening.” her writing · X, 26 Aug 2026

In her ordering of where a correction can live, relying on people to catch it comes last, tagged “ngmi”. her writing · X, 16 Aug 2026 (full text read via a mirror)

synthesis Put together, review stops being a gate and becomes a way to feed the pyramid. Whatever a person notices goes back to the top as a refactor or a lint rule, so nobody has to notice it twice.

grok bot as your outer loop
talk · + audio

* feedback on X
* linear ticket created
* new slack msg
* cron/schedule
* datadog/sentry alert
* etc

**outer loop**a shared Team Bot that everyone on your team can use

**inner loop**agent writes good code, agent verifies it, issues found

When you are ready, she says, Grok Bot is a way to build that outer loop: it has connectors and routines that can kick off Cursor cloud agents and projects, which lets you orchestrate hundreds or even thousands of agents. Her example: every time the team cuts a release, Grok Bot starts a Cursor project that fuzzes the whole build by running the app the way a real user would. It opens a fix for each bug it finds and merges them itself. “As crazy as that sounds”, she says, it works because the codebase is good enough that pull requests tend to be good by default. talk · audio

Grok Bot is her employer’s product, and this part of the talk is also a pitch for it. The slide links to x.ai/bot.

**PRs merged in October**:   10,926

up from 809 in June

**People who merged a PR in October**:   227

up from 15 in June

**Commits reverted in October**:   0.47%

down from 0.98% in June

**Stable client releases**:   ~1 a day

as spoken, no slide

grok bot team merged 11k PRs in octtalk ·

PRs merged per month, 2026. 23,370 in total.




revert ratetalk ·

% of commits reverted. Volume grew about 13 times over while the rate halved and held at about half a percent.




everyone is more productivetalk ·

People who merged at least one PR each month. The product launched on 11 August. She points out that the core team ships much more, and that many casual or drive-by contributors now land changes without much context.

velocity without compromisetalk ·

Fifteen measurements of the app, May against now. Lower is better in every row. Ten got better and five got worse, and the slide shows both.

“there is a ceiling, but electron apps can be decently fast (i am however toying with the idea of a rust rewrite)”. Footer of . On stage she adds that the app is already much faster than many other agent UIs. That comparison is hers and is not measured here. She also describes the baseline as “when we launched”, while the slide labels it “may”.

1. **Correct by improving the codebase first.** Whenever you correct your agent, try to do it in the code before anywhere else.
2. **Start with a lint rule.** Prevent new occurrences of the anti-pattern, then clean up the old ones.
3. **Make your verification story really strong.**
4. **Then automate.** Much of this work is a prerequisite for automation anyway. If the inner loop produces slop, automating it produces more slop, and you pay for it in tokens.

talk · audio

“When you have solid foundations and good organic architecture, you can turn slop into gold, and then you can ship with high velocity without compromising on quality.” talk · her last line

where would you start?
synthesis

Ten questions this guide wrote from the talk, two per layer. Tick what is already true for your repo. Your answers stay in this browser.

### the talk

* **23 photos of her slides**, taken from the audience and cropped to the screen, and a phone recording of the talk.
* The talk itself, on the official AI Engineer livestream, from about 1:00:25 to 1:18:45. The audio of that stretch was transcribed for this guide and every section was checked against it.
* Conference schedule: “All Code Is Slop (Except Mine)”, Wednesday 11 November 2026, 10:10–10:30am PT, Mainstage. Speaker: Lauren Tan, Principal Engineer, SpaceXSI.
* Conference speaker page for Lauren Tan, “known online as poteto”.

### her writing used here

* pstack, her skill collection in Cursor’s plugin repository. Read directly from the repository: the README and the `/correct`, `/no-comments`, `/create-verification-skill`, `/create-formal-verification-skill` and `/statechart` skills.
* Posts on X by @poteto, dated 16 Aug, 26 Aug, 12 Oct and 14 Oct 2026. Author, date and opening text were confirmed through X’s own embed endpoint. X cuts long posts short there, so the rest was read through mirrors.
* The Complete Guide to pstack, part 1 (31 Aug 2026), read through mirrors.
* no.lol, her blog. Its latest post is from May 2020, before any of this, so nothing in the guide draws on it.

### related recordings

* “here’s how i shipped 2,500 PRs last month to production”, an earlier talk she posted as a video on X on 21 Sep 2026.
* Live interview with Matt Pocock and an episode with Peter Yang, both on the hosts’ own YouTube channels. Titles and channels were confirmed. Their content was not used.

### not verified, or uncertain

* **The employer’s name.** She is introduced on stage as Principal Engineer at SpaceX Super Intelligence and says she works on Grok Bot at SpaceXSI, which matches the schedule. The conference bio still says xAI.
* **The audio.** Every transcript behind this guide is machine-made: a rough one from a phone recording in the room, and a cleaner one made from the livestream. Quotes from the audio follow the livestream transcript, lightly tidied, and may not be word for word. Slide text is exact.
* **2,000 or 3,000.** The phone recording has her shipping 2,000 pull requests last month. The livestream audio reads 3,000 on every pass, so the guide uses 3,000.
* **All performance and volume numbers** are her own, from her slides. Nobody outside her team has checked them here.
* **The step chart on slide 9.** Its axis label cannot be read and the slide was caught mid-animation. “Deterministic checks” is inferred from what she says over it.
* **Slide 5’s subtitle.** One word is hidden behind her. “better” is a reading.
* **The diagram on slide 14** is credited to Cindy Sridharan on the slide. Her original article could not be opened to confirm it.
* **The typeface.** The guide uses Playpen Sans because it resembles the slides. The deck’s actual font is not known.

### all 23 slides
