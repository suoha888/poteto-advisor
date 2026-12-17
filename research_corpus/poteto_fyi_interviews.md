# All Agent Interviews, Podcasts & Talks (9+1) · Lauren Tan (@poteto)

- Source: https://poteto.fyi/en/interviews

---

X Native Viral Talk · 2026-09-21 Duration 38:02 · 👁 4.77M · ♥ 22.7K

Watch on X ↗

## here's how i shipped 2,500 PRs last month to production

A talk originally meant for Cursor Compile in London. She couldn't make it because she was livestreaming for Grok @Bot Galaxy, so Lauren made it available free on X. It became her breakout talk of 2026 (over 4.76M views, 22K likes) and directly led to the 65-minute deep-dive live Q&A with Matt Pocock on October 3.

"here's how i shipped 2,500 PRs last month to production
this was originally supposed to be for Cursor Compile in London. i couldn't make it since i was livestreaming for Grok @Bot Galaxy so i'm making it available for free here on X! watch it on 2x speed, i talk slowly"

## Why AI Agents Are Turning Into Bots — Lauren Tan & Matt Palmer

Host & Guests: Host: Latent Space (called Sean / Max in the transcript); guests: Lauren Tan and Matt Palmer (SpaceX SI, Grok Bot)

11,000 PRs is not 11,000 features — under 20% goes to new features; Lauren says pstack will shrink and may even disappear, because the real bottleneck has moved from writing code to intent; her favorite skill is the one-sentence in-your-own-words, which has the agent restate the request in its own words first.

### Figures & Metrics Disclosed

Team PRs in a single month

Total PRs shipped to production last month

Share of those that are new features

The rest is polish, bugs, reliability, performance

Practical ceiling on the number of skills

Matt: "the absolute maximum"

Personal bot count

Asked "do you have ten, twenty?", Lauren said 10 or 15

$60 billion acquisition; 400k weekly actives in September, 800k paid weekly actives in October
@00:01:08

Acquisition and user numbers (host's intro)

The host introducing the Cursor acquisition and Grok Bot's growth numbers

### Actionable Agent Insights (21)

Click timestamp to jump to exact second

00:10:20

Adoption comes in levels: Level one is asking questions directly once connectors are hooked up; level two is looking at your own daily work and asking "if I were going to hire someone for this, could I hire a bot?"; level three is a squad of bots handing work off to one another; level four is where the "factory" arrives — fully automatic from idea to code, deploy, monitoring and bug fixing.

00:12:07

What excites him most about 1.0 is proactivity: Once a bot is connected to enough things it is no longer crippled by missing information, and it can grab information on behalf of someone who is not there (for example, sitting in a meeting for you and hearing a performance-related idea).

00:13:59

The value of the meeting feature is not recording, it is being in the meeting chat at the same time: You can ask it to look up what someone said on X last week — it is like having a Jamie on call at all times.

00:15:30

11,000 PRs is not 11,000 features; the overwhelming majority is polish, bug fixes, reliability and performance, and the team is disciplined about product development.

00:16:43

Lauren expects pstack to get smaller and smaller and to eventually delete skills, because models keep getting stronger; long term it will "dissolve" into principle-only skills.

00:17:24

Her favorite skill right now is in-your-own-words: It is a single sentence: have the agent restate your requirement in its own words. Because agents can already write decent code by default, the bottleneck became intent — whether it actually understood you and is working on the right thing.

00:18:16

Matt calls this one of the most underrated pieces of advice for coding agents: models will run on their own for hours or days, so confirm before it starts that it understood what you want; the best case is that it turns around and helps you clarify your own thinking, including things you had not thought of.

00:22:06

More skills is not better: Every skill's name and description goes into context; past a certain point skills crowd each other out and even the descriptions get truncated.

### ▸ Expand remaining 13 insights (21 total)

00:22:44

Matt's practical ceiling is about 100 skills, beyond which you overflow the context window; there is also "ghost action" between skills, where the mere existence of another skill affects yours.

00:22:57

pstack's countermeasure: Skills all carry disable-model-invocation, so descriptions are not injected automatically and become opt-in on demand; bodies are kept short and detail lives in references and assets. (In repo 0.15.51, 59 of the 60 skill directories carry the field; setup-pstack is the only exception, because it has to auto-load from what the user says.)

00:25:07

Many skills are essentially saved prompts; early skills leaned on "how to do it" (run this command, then that one), and as models got stronger the skills could shrink dramatically.

00:25:44

A skill that reads well to humans is not the same as a skill that performs better for the agent; once a skill is genuinely infrastructure, you should run eval and ablation on it.

00:27:02

pstack's eval playbook builds the rubric together with you, runs the eval with an LLM as judge, and cross-compares judges from different model families, because models favor their own output.

00:28:41

Turning "bugs I have run into" into a checklist and calling it a skill is overfitting; you should distill specific incidents into higher-level principles (such as attack the premise) rather than keeping a running log.

00:30:23

The job of an AI engineer / harness engineer is to do the things that have not yet been trained into the model; once they are trained in, that layer should get thinner or be deleted — system prompts and skills are, at bottom, bug fixes.

00:31:44

Right now the harness carries part of the load for the model; in six months to a year the harness keeps shrinking, but new product experiences may still call for a custom harness.

00:33:15

Models are currently bad at identity: In multiplayer settings they cannot tell who is speaking, and cannot read social cues (who is head of product, who is just an intern walking past); the harness has to cover that.

00:48:47

Design disagreements are settled with feature flags plus internal dogfooding: hide it behind a flag, let people try it, and do not ship without internal PMF; alongside those 11,000 PRs they are also constantly unshipping.

00:53:11

Lauren was burnt out at the start of the year and has since been recharged; her worry is that the AI engineering crowd is running too far ahead and needs to bring other people along with empathy rather than only talking about magic.

00:55:55

"Productivity theater": You can build an entire factory and then have no answer when asked what it produced this week; the measure is always "what did you ship?"

00:59:23

On rewriting Grok Bot: The honest answer is that it is being rewritten all the time — you have to keep reinventing, otherwise you are building tools for six months ago instead of for six months from now.

### Verbatim Transcript Quotes

> "we shipped 11,000 pull requests last month. That does not mean we have 11,000 new features."

> "only maybe, like, less than 20% of those PRs go to new features"

> "in the long term that skill plugin's gonna shrink and shrink and shrink"

> "the bottleneck has really become intent"

> "I think the practical 100 skills is, is, like, the, the absolute maximum."

> "all the system prompt stuff is just bug fixes, and all the skill stuff is just bug fixes because the model doesn't do it yet."

> "you have spent a hundred billion tokens this week. What did you ship?"

## Grok Bot Q&A with Lauren Tan

Host & Guests: Matt Palmer (host); Lauren Tan (guest, Grok Bot team)

An open Q&A during Grok Bot 1.0 launch week: joining meetings, phone calls and iMessage, Slack and team bots, templates, Tailscale access to local MCP servers, usage diagnostics, and the single most valuable engineering tip — write long-lived, stable behavior into a skill and store it in Git (Origin/GitHub), moving it out of the context window and into its own source of truth to avoid long-run context drift.

### Figures & Metrics Disclosed

7% more on the plan, up to 15% more routine runs
@13:30

Usage gain from harness optimization

Numbers a colleague, Sam Sekolin, published that week

Lauren's bot count

"I wanna say, 12-ish bots", adding that you do not need that many

6 bots running 15-20 routines
@14:00

Typical runaway-usage setup

The common pattern Matt sees among users

16-inch 2024 M4 Max / 64GB
@2:01

Lauren's machine

Answering a hardware question during the stream

Concurrent live viewers

Matt: "I was hopeful we hit 28k views"

### Actionable Agent Insights (20)

Click timestamp to jump to exact second

0:39

Of the 1.0 features, Lauren likes shopping and meetings most: The bot can join Google Meet / Zoom, take notes, and can be @-mentioned in the meeting chat to go execute something directly (check Notion, dig through Slack) and reply.

3:54

Usage can be broken down per bot under settings -> usage and billing -> Grok Bot usage; her first money-saving tip is to merge or cut routines.

4:36

Webhooks are the underrated part: Routines wake on a schedule (burning tokens whether or not anything changed), while a webhook is triggered by an external event and only wakes the bot when something actually happened.

5:21

She is looking forward to the MCP events spec, so a bot only wakes when a real event occurs instead of polling the calendar every hour.

6:10

Templates are how you share across accounts: Turn the bot into a template, which generates a public copy with no private data, and the other person installs it in one click.

7:38

A bot gets its own email address (mail.grokbot.com), phone-call ability shipped a week or two earlier, and it can call the dentist or the insurance company for you, handle phone keypad menus, and hand the call over to your phone; you can watch the transcript live and take over at any moment.

9:31

Lauren herself has about 12 bots, but her judgment is that "you don't need that many" — one main bot can do a great deal.

10:31

The Tailscale integration lets machines at home or on the LAN (a Mac mini, say) run MCP servers that the bot can call directly; one user runs it every night with Plex to queue bedtime playlists for the kids, others use it for home network diagnosis.

### ▸ Expand remaining 12 insights (20 total)

13:24

Harness optimizations shipped that week: The same plan now does 7% more, and routine runs save up to 15%; the two big sources of runaway usage are too many routines and routines doing too much work each, and the third is stuffing huge documents or CSVs into context.

17:49

How to handle long-run context drift: Have the bot write a skill for stable, repeated work and store that skill in Origin or GitHub for version control; behavior becomes stable because you moved that rule out of the context window.

19:47

Bot count follows a "chuunibyou curve": First zero, then so many you cannot manage them, then back to "bots as tools" — only problems you hit repeatedly deserve a standing bot; one-off tasks get thrown away when done.

22:19

You can designate a primary bot (the starred one), positioned as a chief of staff.

23:13

Division of labor between Cursor Cloud Agent and the bot: A cloud agent has its own machine and acts as the bot's "little helper"; it disappears once a task is done, and it is also how the bot parallelizes work and separates contexts.

24:12

The coding harness is actually very good at complex work: Matt's video editing flow is Grok Bot -> Cursor cloud agents -> his own backend.

31:23

The biggest anti-pattern is not being ambitious enough: Using Grok Bot only as a chatbot throws away everything that comes with having its own computer, the ability to act on its own initiative, and the ability to use tools and a browser.

33:20

The other anti-pattern is a routine that runs every five minutes — first work out what you are actually running.

33:45

Matt's line in the sand: Do not outsource communication to AI. Writing is thinking, and sending a bot's output straight out is slop in, slop out.

34:14

Lauren does not use a bot for writing either: Voice mode turns into "a string of rapid-fire Q&A", whereas typing forces the brain to work out what it is trying to say; writing is focus and deep work.

36:01

Grok Bot is not a chatbot: A chatbot was the first form of the LLM, while a teammate is the thing that does work for you once it has connectors, routines, Slack and meetings.

1:04:20

What you can give a bot: Anything you would put in a password manager can go into the bot's vault (the bot itself cannot see the password); but never paste sensitive information into a chat, and never into a terminal.

### Verbatim Transcript Quotes

> "you've basically moved that out of the context window into its own truth"

> "the advantage of Grokbot and having its own computer, it's very agentic"

> "I think an anti-pattern is just, like, slop in, slop out."

> "for me, writing is like a form of thinking"

> "You should get 7% more usage out of your plan and up to 15% more on routine runs."

## All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI

Host & Guests: Lauren Tan (poteto), Grok Bot team / SpaceX SI; solo keynote

Lauren Tan uses hard numbers from the Grok Bot team — 11,000 PRs a month with a revert rate steady at about 0.5% — to argue for spending time at the top (widest part) of the "inverted pyramid": deterministic constraints like the codebase, architecture, lint, types and tests, then runtime and formal verification, and only last a small amount of prose rules and skills.

### Figures & Metrics Disclosed

PRs per person in a single month

PRs Lauren herself shipped to production last month

Team PRs in a single month

Total PRs the Grok Bot team shipped to production last month

PR revert rate

"steady at about half a percent", and the relative share is still falling

stable release frequency

cut a new stable version about once a day

Monthly contributors

People who landed at least 1 PR in October, including many drive-by contributors

Change in daily PR volume

In 2024 she reviewed 3 PRs from a colleague a day; now it is about 300

Time to reach thousands of PRs

The author's own investment of time, and she says readers will get there faster

Verification as a share of daily tokens

Citing what Cindy said, which the author says matches her own experience

Share of comments that were banned

Banned 99% of comments in Grok Bot

### Actionable Agent Insights (26)

Click timestamp to jump to exact second

0:42

Last month she shipped 3,000 PRs to production herself. Before agents, the team did not care about code volume, only about outliers.

1:11

The core argument: The meta-skill of a software engineer is to raise productivity massively while maintaining or even improving code quality.

2:03

The inverted pyramid: The first two layers are deterministic (API design, architecture, refactoring, lint, the type system, compilers, tests), the third layer is runtime and formal verification, and only the top layer holds the small amount of prose that needs judgment (rules, skills, agents.md). Time should be allocated in that proportion.

3:15

Every time you correct an agent, first ask whether it can become a deterministic check instead of another line in rules or agents.md; written into code it is far more reproducible.

3:34

The codebase is like a garden: In 2024 she looked at 3 PRs a day from a colleague, now it is about 300; any workaround, anti-pattern or dead code will be copied and spread by the next agent as the established pattern.

5:00

Grok Bot's in-house client framework Dune (think Next.js for Electron) is not novel technically; its value is encoding the lessons of building desktop apps into constraints and lint.

5:26

Any API that "needs delicate judgment to use well" breeds slop, classically React's useEffect; Dune's answer is to ban it outright in product code and allow it only inside Dune's own API, so the whole class of problem is eliminated instead of showing up in code review.

6:10

Use directory structure to carry context: The two top-level directories electron/renderer and electron/main cannot import each other, enforced by a dependency-graph analyzer and lint rules. This is a lesson from Cursor — importing main-thread code into the renderer causes long tasks and jank.

### ▸ Expand remaining 18 insights (26 total)

6:56

Agents treat markdown as a place to write reasons not to comply, and they over-generalize a small correction of yours into a hard rule that must never be broken.

7:25

Back at Cursor, agents loved patching things with setTimeout / requestAnimationFrame / requestIdleCallback, which was really papering over the architectural conflict between VS Code's imperative style and React's declarative style; the result was swarms of timers being created and destroyed, triggering major GC and jank, plus code comments defending those patches.

8:20

Grok Bot decided to ban 99% of comments: Comments go stale, nobody reads them, they give the agent an escape hatch for "doing the wrong thing because the right thing is hard", and they cannot be enforced.

9:01

A lint rule's error message should tell the agent to fix the root cause, the real problem, instead of routing around it.

9:27

Once you have turned corrections into checks enough times, there is less and less for code review to watch, and in the end the agent can merge most PRs itself.

9:40

Code review has shrunk to looking at verification artifacts: Video, screenshots, diagrams, formal verification results.

10:02

Runtime verification means giving the agent the ability to run the code itself and use the debugging tools a human developer would (Chrome DevTools Protocol, for instance).

10:10

The feature map inside the runtime verification skill is a user's-eye map of the product; it provides shared vocabulary so the agent no longer has to guess at "that thing in the left sidebar", and pairing it with a custom CLI that reuses the driver saves tokens and is testable.

10:50

They have started using TLA+ for model checking of major user flows such as multi-device, multi-platform notifications, and Lean to verify that their in-house virtualization library produces no flicker or jitter; it has found several bugs, but it is not a silver bullet, just another layer of tooling.

11:35

They are also trying property-based testing for the UI with the Bombadil library, which has already caught a few UI bugs.

12:05

Cindy's example: Six months ago she could not trust agents because subtle bugs kept getting merged; now she spends 70% of her tokens each day on verification — which matches Lauren's own experience.

12:30

None of these techniques are new; they were simply too expensive and too hard to write and maintain in the past. Agents have pushed the cost down sharply, so we have entered a golden age of testing and verification.

13:39

The team shipped 11,000 PRs to production last month, cut about one stable version a day, and had 227 people contribute at least one PR in October.

14:21

Even as velocity rose, the relative revert rate fell, steady at about 0.5%.

14:30

Performance has not degraded with code volume — launch, starting a new conversation and switching conversations are all faster than at release, even though it is still an Electron app.

16:21

On every new release, Grok Bot automatically spins up a Cursor Project that fuzzes the whole app and build, uses it like a real user to find bugs, opens a fix PR for each bug and merges it automatically.

16:44

Most landed product code no longer needs deep human review, because the codebase itself is good enough that a PR is good by default.

15:40

A warning: If the inner coding loop itself produces slop, automating that loop only produces more slop and demands more tokens poured into it.

### Verbatim Transcript Quotes

> "the job of a software engineer, the meta of being a software engineer is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity"

> "one such lesson is that anything that requires nuance to use well often leads to slop"

> "we decided to just ban 99% of comments"

> "at some point you realize there's there's nothing left to review and you can just let agents merge their most of their own pull requests"

> "last month, our team shipped a ridiculous 11,000 pull requests to production, which is a wild number"

> "the number of uh PRs that get reverted has actually gotten lower on a relative basis and it's steady at about half a percent"

> "And if your inner coding loop uh produces slop, then automating that loop just produces more slop"

> "when you have solid foundations and good organic architecture, you can turn slop into gold"

## The Rise Of AI Coworkers

Host & Guests: Hosts: Garry Tan, Jared Friedman, Craig Cannon; guests: Lauren Tan, Roman Ugarte (core Grok Bot team)

Grok Bot went from first line of code to launch in seven weeks; Roman and Lauren lay out the three design principles of an "AI coworker" (organize work around bots, a bot needs its own computer and tools, always online and proactive), plus the trust ladder for turning an agent into a trusted colleague, the identity and permissions problem in multiplayer, and the engineering loop where pstack encodes human review into the codebase so they "do not read PRs, only artifacts".

Note: this entry is extracted from the early part (0:00-33:16) and the tail (49:18-1:00:06) of the public full transcript; there are missing segments in the middle of the fetched transcript window, and nothing in the missing range has been guessed or filled in.

### Figures & Metrics Disclosed

First line of code to launch

Grok Bot from internal prototype to shipping

previously 2,000+/month, now 4,000+
@22:35

Personal PR volume (as asked in the interview)

Jared asking: "you were at 2,000-something, now over 4,000?"

PRs per person in a single month

Roman: "Lauren is putting up 4,000 PRs a month"

Views on the dev workflow talk

Jared: "over 4 million views"

Messages to collaborate on a single feature

The whole feature was done inside one 200-message Slack thread

Customer feedback per day

The volume Sandy handles every day

### Actionable Agent Insights (21)

Click timestamp to jump to exact second

0:28

Grok Bot was an internal incubation project that went from first line of code to launch in only seven weeks.

1:09

Three design principles: Work is organized around bots, not around chats or files; a bot must be able to use the same tools a human uses (which is why it gets its own computer, not just MCP); a bot is always on and comes to you proactively instead of waiting to be poked.

3:44

Trust is granted in stages: First small personal tasks -> then an outcome or objective instead of a task -> finally a whole job. The marketing team has already handed Google Ads / Facebook Ads logins and budgets to a bot and has it collaborate with the design team's bot on A/B testing creative.

5:08

Lauren frames Grok Bot as her outer loop: in the past she would go talk to colleagues on Slack and then manually copy the context to an agent; now the bot sits where the work happens (Slack threads, X) and the "last mile" is automated.

6:49

How to split up bots depends on your brain: It can be horizontal (one bot per customer) or vertical (one bot per function); she does not have many bots herself, but she does have a few specialist bots.

9:00

Roman's analogy: When you hire, you hire someone who wakes up thinking about one problem, not a super-individual who cares about 100 things at once; so it is a small squad of bots each caring about one thing, managed by the domain expert who understands that problem, like an apprentice.

14:46

Multiplayer is the unsolved problem: In a Slack thread the bot does not know whose word to follow, who the domain expert is, or who has decision authority — "like onboarding an employee with no EQ and no social awareness of the room".

16:21

The approach to identity and permissions is to go back to "how would you do this for a human": Give them a computer, give them credentials, scope by role and seniority, widen permissions as trust grows — no need to reinvent a parallel system.

### ▸ Expand remaining 13 insights (21 total)

21:20

A three-step trust ladder: Read-only, cannot act -> can complete a task end to end -> owns an entire job responsibility and keeps watching one outcome. DataBot (read-only database access, answering questions in Slack) and the procurement bot are the most successful step ones.

22:56

Lauren's real loop: She drops a video link from X into Slack and asks "what would it take to support this feature"; the bot spins up a Cursor cloud agent (with its own VM and computer), runs the Grok Bot app on its own machine to prototype, and brings back video and screenshots.

25:09

The whole feature was done inside one 200-message Slack thread; she never opened Cursor and never read a PR, she only looked at the artifacts.

26:00

Getting there depends on upfront investment: The skills have to be right and the codebase needs guardrails and constraints — encoding the time previously spent on human code review into the codebase, static analysis and tooling (such as pstack).

27:05

The internal repo has pstack installed, and the internal version renamed poteto mode to lauren mode; the cloud agents a bot spins up can use the same skill set.

27:38

pstack was inspired by Garry Tan's gstack; the metaphor is the set of knives a chef brings — every chef carries their own knives into whatever kitchen they work in; she encourages everyone to fork it into their own.

30:49

Roman: Engineering work used to be entirely solo and private, so nobody else at the company could learn from it; now it happens in the open in Slack, and whoever sees it nearby copies it the next day, so the top 1% way of working spills over to the whole company.

49:18

The Grok Bot desktop app is still Electron: Imports between main and renderer are explicitly banned, because the renderer is extremely sensitive to long tasks and heavy work there drops frames.

49:46

Once that rule is baked into lint and dependency-graph checks you never have to think about it again; the result is that the usual "fast at first, rotten later" trajectory of heavily AI-written apps did not happen, and performance has stayed stable.

52:20

Roman: Lauren does 4,000 PRs a month; the bottleneck has moved from engineering implementation to team alignment — roadmap, vision, what counts as good, what counts as great.

53:46

Sandy's pipeline swallows thousands of pieces of customer feedback a day (in-product, support channels, X); small bugs get reproduced, fixed and merged directly, shipping automatically at 3 a.m. with nobody needing to look.

54:24

But changes to the core pixels users see every day do not go automatic: It runs on internal dogfooding, leaving a change in longer than is comfortable; no internal PMF means no ship, and half internal PMF also means no ship.

55:05

Her factory points only at software maintenance (performance, bugs, experience pain points), not feature development; human judgment and taste do not go out of date, because software is made for people.

### Verbatim Transcript Quotes

> "Grokbot is meant to be this product where you can create AI teammates. And we mean that seriously."

> "It's as if you were to onboard an employee who has no EQ and no social awareness of the room."

> "I didn't even look at Cursor for this project. We did it all in this Slack thread. It's got 200 messages"

> "it involves investment into making sure you have the right skills, your code base has good guardrails and constraints"

> "we explicitly forbid importing between those two things"

> "you can have quality and you can have quantity I think you can have your cake and eat it too"

> "Lauren is putting up 4,000 PRs a month"

> "I don't think that's going to go out of style personally"

## LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX

Host & Guests: Host: Matt Pocock (Total TypeScript, X: @mattpocockuk); guest: Lauren Tan / poteto (Cursor, now SpaceX AI)

Matt Pocock does a Q&A around that viral "2,500 PRs in a month" talk: Lauren explains the trust ladder, verification and deterministic CLIs, treating the environment as the work, and how the inner and outer loops turn a bug report into an auto-merged PR.

### Figures & Metrics Disclosed

How I shipped 2,500 PRs to production last month

It blew up when I posted it on X... about 3 million views

8 god files / 10,000+ lines
@31:32

The first few versions of Grokbot consisted of about 8 god files, each at least 10,000 lines

more than 10 chiefs of staff
@52:11

It is as if I have more than 10 chiefs of staff, each owning one area

If a batch of issues suddenly lands, say 30 at a time

10 verifier agents vs 1
@53:32

Full autopilot burns a lot of tokens; you can dial 10 verifier agents down to 1

TypeScript has a 25,000-line type file (Matt Pocock chiming in)

### Actionable Agent Insights (7)

Click timestamp to jump to exact second

1:58

The trust ladder starts from "I don't want to micromanage an agent anymore": The starting point was not a grand plan: after leaving Meta she took a month off for burnout, and while building a side project she found herself spending huge parts of the day watching one agent, so she started writing "how I would do it" down as skills (the early open-source project poteto/noodle, with its skills and brain directories), which later became the foundation of pstack. She also admits she could not measure whether the skills helped at the time — it was "flying blind and changing things mid-air".

5:03

Verification is what makes a loop a loop; otherwise you are just a human proxy: She describes working on agents window performance at Cursor as being a meat proxy between the agent and Chrome DevTools: if the agent cannot see the result of its own work, it cannot really iterate. Only once it can run things itself and pull traces is there a loop, and only then is hill climbing possible — give it a scoring rubric and let it keep improving toward the score. She considers this the single most important capability in pstack.

19:39

Extract the deterministic part into a CLI or script and leave only judgment to the model: Her principle: work is a gradient from "pure judgment" to "purely mechanical", and the mechanical part (AST-based codemods, running Playwright and CDP to gather data) should be frozen into a CLI inside the skill, so judgment is spent only where judgment is really needed. This also fixes a concrete waste: early on every agent rebuilt its own verification script, threw it away when done, and the next agent started over.

6:47

Domain expertise is worth more now: the bottleneck moved from the model to stating your intent clearly: The stronger the model, the less the agent is the bottleneck; the question is whether you can express the goal clearly. Her corollary: someone with deep domain experience (a doctor, a lawyer) who understands a little technology can build a great product as long as they can articulate the vision; conversely, someone who cannot state intent will not build the right thing even with the strongest model.

26:14

The environment is the engineer's new job: make bad code impossible to write: She says outright that "the engineer's new job is to spend time on the environment". Dune is like an internal Next.js: extremely strict lint, one directory per feature, auto-discovery through a registry, only one correct way to write things, so the agent does not have to think about where something goes. The counter-example is that the first few versions of Grokbot consisted of 8 god files of 10,000+ lines each. Her creed is to turn every error she observes into a lint rule, or make the codebase such that "you cannot write it that way".

34:52

Inner and outer loops: Grokbot takes in outside signals, Cursor Projects dispatches sub-agents: The inner loop is the agent engineering team writing code toward "a snapshot of your intent"; the problem is that the snapshot goes stale, while new information lives in Slack, X, Linear and email. Her approach is to have Grokbot's bot run routines subscribed to those channels, and when it finds a bug, hand it to a coordinator agent in Cursor Projects (in the cloud, with its own computer, doing only management and dispatch). That way a batch of 30 issues can be looked at together to find the shared root cause instead of each being fixed over and over separately. She traces the principle back to Netflix's context, not control.

49:34

Sample instead of reviewing everything, and change the environment instead of the individual agent: "You cannot taste every dish that comes out of the kitchen." Her approach is factory quality control: every day, read a sample of the PRs agents wrote closely and look for inefficiency and bad patterns; if it is a one-off, ignore it, but if several agents keep making the same mistake, go change the skill, the constraints, the lint, the type system — not scold that one agent. pstack's full autopilot spawns a swarm of verifier agents per PR that open the app like a real person, fuzz it, find regressions and fix them until it can land — she replaces line-by-line review with "reading the commit history in the morning".

### Verbatim Transcript Quotes

> "I was the meat proxy between my agent and Chrome DevTools."

> "I think that the single most important skill that should be in your toolkit is verification"

> "I almost feel like the new job of the engineer is really to to spend time on the environment."

> "you also, you know, for scale, you cannot be tasting every single dish that comes out of your kitchen"

## We Built Grok Bot. Here Are Our 14 Best Bots | Peng Zheng & Lauren Tan

Host & Guests: Host: Peter Yang (Creatoreconomy, X: @PeterYangYT); guests: Peng Zheng (head of design, Grok Bot, X: @pengzheng\_), Lauren Tan (engineering, Grok Bot, X: @poteto)

Grok Bot's design and engineering leads break down 14 bots they use themselves: from a chief of staff that buys supplies, to bots pulled into a group chat to debate each other, to an eng lead bot that only decomposes tasks and an engineering pipeline that merges automatically — the core idea is "watch it first, then correct it, then write it into a skill before you let go".

### Figures & Metrics Disclosed

If nobody is interested, it automatically drops the price by 5 dollars every week

My workflow became: I only do the first 5% — set up the system, make one keyframe, then let it fill in the whole flow

If a routine runs every 10 minutes, that is a huge number of wake-ups (and burns a lot of quota)

This bot has a routine that scrolls X; I set it to check all mentions about every 30 minutes

The description says: never do work yourself, always delegate to those four bots

### Actionable Agent Insights (7)

Click timestamp to jump to exact second

1:23

Bots are split into work and life, with the chief of staff as the default router: Peng divides his bots into work and life, and the one he uses most is the chief of staff: if you don't know who to hand something to, drop it there. It can act across tools in one continuous stretch — buying 3D printing filament, it not only places the order but also writes the color and quantity into the Notion inventory sheet, closing the loop from purchase to stock.

2:26

One prompt strings together a multi-step business chain, and for the missing step the bot asks another bot itself: The used DJI microphone example is typical: check the current price on the official site, compare the lowest local listings and competitors, write the description in your past copywriting style, publish it, and drop the price $5 a week if nobody bites. When it needs "how I used to write copy", it goes and asks the writer bot rather than having a human paste the context again — that is closer to handing over the whole process than single-point automation.

6:41

Pull several bots into one group chat and let them debate: For a big task that needs multiple perspectives, Peng has the PM generate three bots with different roles into the same group chat and drops in an idea for them to discuss. @-mention one bot and only it replies; with no mention they each decide whether to chime in. He points out what is harder here than in other AI products: keeping each bot's context clean while letting them share one conversation.

8:01

A bot is a persistent character, a chat is a disposable consumable — abstract what is reusable into a role: His framework: in most agent products a conversation is short-lived and throwaway, and you only care about the current three or five; a bot, by contrast, is a character with a name, an identity, memory and tools. Sink the reusable capabilities (memory, preferences, tools) into the role and open a separate session per project, and you get both. He also clarifies that the same bot in a group chat and in a DM is the same entity, with synchronized state.

18:09

Let bots design bots: Dr. Eggbot and its periodic audit: Lauren's Dr. Eggbot is "the bot that builds bots", generating new bots to the engineering rigor she asks for, and auditing on a schedule: it goes through all your bots and chat history, points out where a given bot repeatedly gets it wrong, and suggests adding a skill, swapping the bot, or changing the routine. It also checks whether existing routines are too dense — a frequency like "wake up every 10 minutes" burns a lot of quota.

25:39

The eng lead bot only decomposes, delegates and supervises, and never does the work itself: She hard-codes it in the bot description: the eng lead's job is to break the task down, assign it and supervise other bots, "never do work on your own". Each engineering bot in turn does not do the heavy lifting itself either but spawns a cloud agent (with a choice of model and reasoning level), so the whole structure is a scalable agent swarm: chief of staff -> eng lead -> engineering bot -> cloud agent.

39:55

Trust is earned one level at a time: observe -> correct -> write it into a skill -> then put it on a routine: Her path is concrete: spend time watching the bot work and correct it on the spot; once a round runs smoothly, freeze it into a skill; only when you can type a single /expense-report and get it right first time do you dare turn it into a routine (for example, automatically filing an expense when an email with a receipt arrives). So "can I let go" is not a question of nerve, it is a question of whether you have first watched it do the thing and can repeat it.

### Verbatim Transcript Quotes

> "Sometimes I actually don't even look at the PR until after it's landed and then I'm like, "Oh, okay. Yeah, that looks good.""

> "I think it ultimately comes back to trust, right? Like how much trust are you willing to give your agent or your bot to be able to do a task for you?"

> "Or sometimes like my workflow has become I will do the first 5%."

> "we created a lot of technical jargon and concepts that like my mom would never know what is a soldout MD"

## How a SpaceX AI Engineer Builds a Team of AI Agents

Host & Guests: Host: Colin (at 4:20 in the transcript Lauren invites questions using that name, so he is inferred to be the host; info.json has no host information); guest: Lauren Tan (Cursor / SpaceX AI, X: @poteto)

Another cut of the same talk, with a sharper position up front: AI should be a pair programmer, not something that writes code for you and certainly not something that thinks for you; then it walks through verification -> skill -> eval -> cloud -> refactor as the order for turning one person into a team of agents.

Note: Cmoh-yR-usA (uploaded 2026-08-25, 59:41) and 7jeWwLvx0F0 (uploaded 2026-09-26 on the Perfology channel, 55:04) are two different cuts of the same Lauren Tan talk; this archive keeps the segments and timestamps unique to each version rather than piling up duplicates.

### Figures & Metrics Disclosed

Last month I shipped 1,000 PRs, which is pretty absurd

It is only the 12th this month and I am already close to 800 PRs landed

I woke up today to 20 PRs already landed

Refactoring Grokbot onto the new architecture took me over 600 PRs by my count yesterday

PR size ranges from 50 lines to over a thousand

99% of the time the comments an agent writes are about irrelevant history

To get 60fps, every frame has to complete within 16 milliseconds

"I'm going to ship 100 PRs this week" while understanding almost nothing of what you are doing — this is exactly the mindset she criticizes

### Actionable Agent Insights (7)

Click timestamp to jump to exact second

0:00

Positioning: AI is a pair, not a tool for outsourcing thought: She opens by explicitly rejecting two ways of using AI: as a replacement for writing code, and worse, as a way to outsource thinking. She names the performative pressure in the industry: "I have to ship 100 PRs this week" while understanding almost nothing of what you are doing. That sets the tone for every method that follows: speed has to be built on understanding and verification.

0:48

Do the math first: the coding time you save gets eaten by review: Her measured experience is that AI does save time writing code, but she spends more time reviewing what the AI wrote and correcting it. So chasing generation speed alone is pointless; either make verification solid or do not talk about speed. She also mentions trying a flow where the AI writes the spec first and a human reviews the spec before implementation.

5:56

Verification is the only skill that turns "guessing" into "running the real thing": Her definition of verification is concrete: the agent can run the code, capture CPU traces and heap snapshots, boot an iOS simulator — whatever way a user touches the app, it can do the same. And she offers the test: without verification you are the verifier, you are the bottleneck, and the workflow simply cannot be parallelized.

10:25

The feature map fills the gap of "the agent doesn't know what this app looks like": She describes a real predicament from Cursor's agent window: give the agent a trace screenshot and it confidently says "it's probably this one", then fixes the wrong place. Even after adding control it did not help — it did not know where the sidebar was. The feature map spells out each feature's entry point, keyboard shortcuts and DOM selectors, so even a bug report of one screenshot plus three question marks can be handled. pstack ships create and maintain skills that generate and maintain it automatically.

17:47

Eval is the unit test for a skill, and it can "hill climb": The flow: the coordinator sets the rubric first, then spawns a batch of sub-agents that run in their own directories, with the directory names disguised so the agent does not notice it is being evaluated; you can run across models, and you can use /loop to keep cycling until 10/10. She says she runs it on every skill change, and that this is exactly how she trained the verification skill itself.

23:57

See it clearly locally first, then move it to the cloud to scale: Building verification should start locally, because you can watch with your own eyes how the agent interacts with the app and calls those interfaces; but the real payoff is cloud agents — she herself has gone almost all-in on the cloud, because the environment and skills you invest in once benefit the whole team and the whole company (the example of Benny reproducing a bug). She also warns: do not spawn hundreds of cloud agents before you trust one agent, that just burns tokens.

29:34

Greenfield carries the most risk and the most opportunity: start with hard constraints: Her judgment: a brownfield project that already has frameworks, conventions and guardrails (big-company infrastructure is designed for "the least experienced engineer") can actually go well with agents; a greenfield project that was fully vibe coded has no guardrails at all, so the agent takes the easiest path and the codebase grows into something nobody can read. So start with hard constraints from day one — the harder the constraints, the more you can let go later.

### Verbatim Transcript Quotes

> "personally I think that uh the best use of you of AI is really as like a like a pair like someone you're pair programming with and not someone as not not a not a tool to just replace the act of writing code or worse outsourcing your thinking."

> "although when I use AI I save some time you know writing the code I actually find myself spending more time reviewing what the AI did and like correcting it."

> "I've gotten to a point where I I don't really look I really don't look at the code anymore."

> "the shortest the shortest path is the best path"

## Lauren Tan XAi Grokbot

Host & Guests: Host: Colin (at 4:20 in the transcript Lauren says "feel free to jump in if you have questions, Colin", so he is inferred to be the host; info.json has no host information); guest: Lauren Tan (Cursor, X: @poteto)

With a deck and a live demo, Lauren Tan lays out in full how she climbed over five months from "staring at one agent" to "agents merge their own PRs": the verification skill, the feature map, using eval to maintain skills, and using the Dune architecture to make bad code impossible to write.

Note: Cmoh-yR-usA (uploaded 2026-08-25, 59:41) and 7jeWwLvx0F0 (uploaded 2026-09-26 on the Perfology channel, 55:04) are two different cuts of the same Lauren Tan talk; this archive keeps the segments and timestamps unique to each version rather than piling up duplicates.

### Figures & Metrics Disclosed

Last month I shipped 1,000 PRs, which is pretty absurd

It is only the 12th this month and I am already close to 800 PRs landed

I woke up today to 20 PRs already landed, and I reviewed them right on main

Yesterday I did the math: refactoring Grokbot onto this new architecture took over 600 PRs

PR size ranges from 50 lines to over a thousand, depending on what is being done

99% of the time the comments an agent writes describe history that has nothing to do with the code

To get 60fps, every frame has to be painted within 16 milliseconds

### Actionable Agent Insights (7)

Click timestamp to jump to exact second

00:05:20

Start by admitting the trust curve: if you don't trust one agent, forget parallelizing a hundred: She draws her history with agents as a curve: early on she was fully in the loop, watching every output and sitting there prompting, and because she did not trust it she could not parallelize — if you do not trust one agent's output, how would you dare spawn a hundred. Where she is now is agents merging PRs themselves, and reviewing 20 already-landed PRs at once in the morning. There is no shortcut, because this curve is really your own personal trust in agents.

00:07:44

Verification is the first skill: make it actually run, instead of guessing from a screenshot: She thinks verification is the most important thing in the toolbox when working with agents: the agent can run the code, capture CPU traces, capture heap snapshots, boot an iOS simulator — anything a user can touch, it can run itself. It does not guarantee the agent writes good code, but at least it can write correct code. Without this skill you are the verifier and the bottleneck.

00:13:20

Give the agent a feature map: teach it how to get to each feature: Control alone is not enough — the agent opens the dev build but does not know where the left sidebar is or how to click the PR tab, so it stumbles around. Her solution is to attach a feature map to the verification skill: how you get into each feature from the user's point of view, which keyboard shortcuts exist, even the DOM attributes the CDP selectors use. That way even a low-quality bug report of "one screenshot plus three question marks" can be located. pstack provides both create and maintain verification skills to keep it up to date.

00:21:25

Use eval to maintain skills: treat a skill like code and write it unit tests: Her mental model is that "eval is the agent's unit test", and no special framework is needed. The approach is to have the coordinator produce a scoring rubric first, then spawn a batch of sub-agents, giving each its own directory and disguising the directory names, because an agent can tell it is being evaluated and changes behavior the moment it does. Run it on every skill change; you can also evaluate across models, and use Cursor's /loop to iterate until 10/10.

00:23:17

A skill is not thought up, it grows out of failures: She stresses reading the tool calls, reading the code, reading the agent's thinking blocks, to see exactly which step it cut corners on or drifted at — it was seeing that the agent had not read the files it should have read that convinced her it was hallucinating. Every failure mode she sees adds one line to the skill (don't guess, go search the code, use more sub-agents). Maintaining skills is hard and requires the taste of "sitting in the passenger seat" rather than being a passive observer.

00:26:08

Move verification to the cloud and the payoff goes from you to the whole company: She recommends building locally first because it is observable; but the real leverage is cloud agents: after spending some time configuring the environment, those verification skills make not just you stronger but the whole team and the whole company stronger. The example is the bot "Benny" running Cursor on its own desktop in the cloud, using the same skill set to reproduce a user-reported bug and tell you straight away that "this bug is already fixed on main, it just needs a new build".

00:46:48

Use architecture and CI to make bad code unwritable, instead of catching it in review: Dune is the internal framework she built for Grokbot (she describes it as "an internal Next.js for Electron apps"): one directory per feature, useEffect banned, even code comments banned (because 99% of comments describe unrelated history), and an import dependency-graph check between electron main and renderer. The principle is "the shortest path is the best path" — agents love shortcuts, so pave the shortcut into the proper road. She also spells out the hierarchy: CI, lint and the compiler are hard constraints, while rules, skills and bugbot are soft constraints, and with soft constraints alone the codebase eventually turns into garbage.

### Verbatim Transcript Quotes

> "for me I think the most important skill that you should have in your toolbox when you work with agents is verification."

> "you don't have a verification skill, you are the verifier, right? You you're the bottleneck."

> "the shortest the shortest path is the best path."

> "before AI sloth, we had human sloth"

## Are Agents About to Replace Software Engineering? | Lauren Tan and Roshan Sadanani

Host & Guests: Host: an MTS host (no name appears in the transcript); guests: Lauren Tan (Cursor engineer, X: @poteto), Roshan Sadanani (Cursor)

On the same day Grok Bot and Grok 4.6 launched, Cursor's Lauren Tan and Roshan Sadanani use live demos to show that treating a bot as a colleague with an identity, its own computer and routines, and writing engineering rules into hard CI constraints, is what lets a human step back from writing code to reviewing code.

### Figures & Metrics Disclosed

On Cursor Bench 3.2.2, Grok 4.6 extra high scores 70.8%, at an average cost of 2.81 per task

For comparison, Fable 5 Max scores 70.5%, but at a cost of 17.32 per task

Suppose you only have a 20-dollar monthly budget for all AI tasks; if per-task cost falls, you can do more tasks

### Actionable Agent Insights (7)

Click timestamp to jump to exact second

11:43

Give a bot three things first: an identity, its own computer, routines: The Grok Bot product shape came directly from Lauren's own bot "Benny": she wanted an agent to fix bugs automatically while she slept, so she gave the bot an identity, a computer of its own (able to log into all your tools), and then put recurring tasks on it. In the demo the marketing bot logs into LinkedIn in Chrome on its own screen and publishes the post, showing that "persistent agent plus independent environment" is closer to a usable form than waiting for an answer in a chat box.

12:37

Turn "feedback -> fix" into one closed loop, leaving the human only to review code: She says that now, whenever someone gives feedback on Grokbot, her bot goes and fixes it automatically, and she personally only reviews the code the agent hands over. The key is not making the agent stronger but connecting "where the signal comes in" to "the agent that takes action", removing the human relay in between.

14:15

Dispatch with a chief of staff, execute with agents divided by feature: Her coordinator agent doubles as chief of staff: it knows the calendar, can message other agents directly, and checks their progress; when it finds a bug it assigns the task to the bot team where each agent owns one feature. The output is not a sentence but PRs that can be reviewed directly, plus screen recordings and screenshots.

15:13

Let a bot kick off cloud agents to turn "one person" into a production line: An understated but critical capability: once cloud agents are configured in Cursor, Grokbot's bot can kick them off itself. So the bot handles discovery and triage, the cloud agents handle long-running tasks, and the next day the human only faces a stack of PRs waiting for review.

18:21

The engineer's new job is maintaining the environment: refactor, rewrite, turn rules into hard constraints: She stresses continuous investment in refactoring and even rewriting, so that a "less smart" agent can still work well in the repo; and encoding rules and style guides into lint rules or hard constraints that fail CI outright. That way quality does not depend on whether the agent remembers each time, but on the fact that it cannot get around it.

20:47

Think of yourself as the head chef: design the kitchen, train the team, keep quality control: She compares herself to the head chef of a Michelin kitchen: no longer cooking every dish personally, but hiring and training a team of bots (through skills, and through refactoring so they write code your way), while she owns plating and the quality gate. In that structure, every engineer on the team can have an agent squad of their own.

25:58

Cost efficiency is capacity: the same budget runs more tasks: Her judgment is blunt: if you only have a 20-dollar monthly AI budget and per-task cost falls, you can do more — more bots, more code. That is why she is bullish on the model path of "smarter at the same token cost", which is the selling point of Grok 4.6 over 4.5.

### Verbatim Transcript Quotes

> "I kind of think of my agents as sort of like uh like a kitchen, a Michelin kitchen"

> "every time someone gives us feedback on graphbot my bots are automatically going off and fixing them for me and I just like review their code."

> "It's actually remarkable how much of Grockbot was built with Grockbot too."

> "things like encoding your rules and your style guides into actual uh like lint rules or hard constraints that uh you know fail CI"

No interviews or talks match your query.
