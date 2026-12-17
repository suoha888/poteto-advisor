# swyx @NeurIPS & AIEi Sydney 🇦🇺🦘 - 🆕 Deep Dive on Grok Bot 1.0  @poteto tells her bot to go talk to a co...

- **链接**：https://x.com/swyx/status/2128724609763877013
- **发布者 / 频道**：swyx @NeurIPS & AIEi Sydney 🇦🇺🦘
- **发布日期**：20261204
- **时长**：1:02:40
- **字幕状态**：已提取完整字幕 (91446 字符)

## 简介

🆕 Deep Dive on Grok Bot 1.0  @poteto tells her bot to go talk to a coworker’s bot in Slack, figure out the change, and come back with a PR.  We got Lauren and @mattyp at AI Engineer CODE to show us what happens when everyone on the team gets a bot.  02:35 Why agents are showing https://t.co/CWBTiLCSTa

## 逐字稿（Transcript）

[00:00:00] We shipped 11,000 pull requests last month
[00:00:02] That does not mean we have 11,000 new
[00:00:04] features
[00:00:05] If I didn't have this thing for like a week
[00:00:07] I'd be cooked, you know?
[00:00:08] Like today I'm at AIE
[00:00:10] my bot's attending my meetings for me
[00:00:12] I can barely get two
[00:00:14] bots to talk to each other and be coherent
[00:00:16] right? Hey
[00:00:17] go chat with Ian's bot and figure this
[00:00:18] out and come back to us with a PR
[00:00:20] Hey, listeners
[00:00:21] Today we're finally doing a Grok Bot episode
[00:00:23] This is part of our ongoing AIE code
[00:00:25] coverage. We recorded a bunch of episodes on
[00:00:27] the state of coding
[00:00:28] and we've been close to the cursor and Grok Bot story
[00:00:32] ever since cursor was five people
[00:00:33] if you remember one of our earliest podcasts
[00:00:35] we did with them
[00:00:36] This year
[00:00:37] we did a podcast with cursor on their third era
[00:00:41] what they called their transition to the cloud agents
[00:00:43] because
[00:00:44] they had an all hands at the start
[00:00:46] of this year. Very dramatic
[00:00:47] basically saying that the IDE was dying and
[00:00:50] you know, I think they
[00:00:51] you might have seen a lot of
[00:00:52] fears that people were unsubscribing from cursor for
[00:00:54] cloud code
[00:00:56] they managed to transition enormously well
[00:00:58] obviously
[00:00:58] they launched Grok Bot in August
[00:01:01] as well as, working on the SpaceX acquisition and finally
[00:01:05] which also finally closed in August for sixty
[00:01:07] billion dollars
[00:01:08] They announced four hundred thousand weekly users in
[00:01:11] September
[00:01:11] and eight hundred thousand paid weekly users in
[00:01:14] October
[00:01:15] And they started launching
[00:01:16] enormous amounts of
[00:01:18] velocity on just like features and features and
[00:01:20] features and got enormous distribution on X
[00:01:22] for obvious reasons
[00:01:24] And in parallel, Lauren and Matt, the two guests for today
[00:01:29] have been really taking off
[00:01:31] Matt has been famous for his
[00:01:33] change logs that he's been talking about
[00:01:35] First met Matt when he was working on DevRel at Replit
[00:01:38] and he actually authored a post on dx.tips
[00:01:40] my DevRel advising site
[00:01:42] on how to make great videos
[00:01:43] And then he showed
[00:01:45] exactly how good he is at
[00:01:47] making developer videos that people love
[00:01:50] some of his top videos take
[00:01:51] have like forty million views on his posts
[00:01:53] and Elon obviously being his reply guy
[00:01:55] is a really good thing for him
[00:01:57] career-wise
[00:01:58] And of course, Lauren now Is
[00:02:01] the top AIE speaker of all time
[00:02:04] of all time, you know, just like a month after
[00:02:07] AIE
[00:02:09] So this team is obviously enormously cracked
[00:02:11] and we are recording this on the occasion of Grok Bot 1.0
[00:02:15] which if you didn't see the launch post
[00:02:18] is basically Grok Bot bundling up a few ships
[00:02:21] multiplayer teammates, proactive teammates, as well as more capabilities
[00:02:26] more computer use, more connections
[00:02:27] and just more production capabilities that
[00:02:31] merit the 1.0 release
[00:02:33] Something I've been tracking
[00:02:35] in just in general for the agent space
[00:02:36] is this transition from agents to bots
[00:02:39] And at the superficial level
[00:02:41] it seems kind of similar
[00:02:42] basically that bots are just like a cooler
[00:02:45] shorter, more human representation of the word agents
[00:02:48] But I think it's subtly changing
[00:02:50] especially
[00:02:51] when people are exploring this space of personal
[00:02:53] agents with muse and instincts and
[00:02:55] dots and duets and all these other
[00:02:58] similar functionalities
[00:03:00] And what bots seem to represent is a more digital coworker
[00:03:04] right? This is something that
[00:03:05] we covered in the Anthropic IPO podcast
[00:03:08] And it's always learning
[00:03:10] it's joining your meetings
[00:03:12] it's being proactive
[00:03:14] much more that sort of next generation of
[00:03:16] agents that
[00:03:17] originally people were trying to call different things with agents
[00:03:20] like proactive agents or ambient agents or continual learning agents
[00:03:24] Now, you know
[00:03:25] I think
[00:03:26] everyone's sort of bundling those concepts up into
[00:03:27] bots
[00:03:28] The only
[00:03:29] other direction that I see agents evolving in
[00:03:32] and the end of 2026 Is this concept of engines
[00:03:35] which we've talked about on the podcast as well
[00:03:37] and we'll be doing more coverage in 2027
[00:03:39] I'm pretty sure
[00:03:40] Also in this trend is Cognizant buying Poke.com
[00:03:43] which is one of the earliest text messaging bots
[00:03:46] and turning it into Devon bots
[00:03:49] which has now become one of Cognizant's fastest
[00:03:51] growing products of all time
[00:03:53] So there's just a lot
[00:03:54] a lot, a lot of activity
[00:03:55] This is one of the
[00:03:56] single most important areas of AI engineering
[00:03:58] and we're excited to dive in
[00:04:00] We cover a lot of like the implementation details
[00:04:02] the use cases, the disagreements on the team
[00:04:04] the origin stories, and the recommendations to engineers
[00:04:07] So I'm excited to dive into this episode
[00:04:10] And this
[00:04:11] and this episode is made possible by Jira
[00:04:13] from Atlassian
[00:04:14] Manage your agents warm
[00:04:15] but keep the receipts. Every session
[00:04:17] every decision, every PR, visible in one place
[00:04:20] shared context for teams and agents
[00:04:22] Learn more at jira.dev
[00:04:23] and thanks to Atlassian for supporting this episode
[00:04:26] Now on to the episode
[00:04:29] Okay, we're here at AIE with two of the superstars
[00:04:33] friends of, the pod
[00:04:35] Lorne Tan and Mark Palmer from SpaceXSI
[00:04:38] Welcome
[00:04:39] Thanks for having us
[00:04:41] Congrats on the success
[00:04:41] actually, just overall, in general
[00:04:43] Like, I've followed you guys since before you were at
[00:04:46] SpaceXSI
[00:04:48] and, you've launched basically the top consumer coding agent and
[00:04:53] like, personal agent
[00:04:55] How's that feel? What's the
[00:04:56] what's the journey like? How does it feel
[00:04:57] Lorne?
[00:04:59] Definitely quite surreal. I think
[00:05:01] you know, when we were first building Grok Bot
[00:05:05] there was a lot of internal excitement and
[00:05:07] product market fit of it
[00:05:09] And so we're just super
[00:05:11] happy that
[00:05:12] everybody else outside of our company is also
[00:05:14] enjoying Grok Bot so much
[00:05:16] So
[00:05:17] it is quite surreal from that point of
[00:05:18] view that many months ago we didn't have Grok Bot
[00:05:21] and now we do
[00:05:21] and we're, like
[00:05:22] shipping at a very intense velocity
[00:05:24] but
[00:05:25] really appreciative of everyone who's interested you know
[00:05:28] trying out graph art and
[00:05:30] thank you to our
[00:05:31] you know our users
[00:05:33] for you know for using graph art
[00:05:35] Hundred percent. And you know
[00:05:36] that's I think one thing that's
[00:05:38] it's
[00:05:38] easy to forget when you're making software is
[00:05:40] that the goal is to help people
[00:05:41] And so it's
[00:05:43] one of the reasons it's really fun to
[00:05:44] be on X is because you can directly
[00:05:46] hear from users that you're helping
[00:05:48] and so, whether that's good
[00:05:50] they're telling you
[00:05:51] how useful the product is or when things break
[00:05:53] they're telling you how much they depend on
[00:05:55] the product. It's like
[00:05:56] oh wow, this is real
[00:05:57] And, and this is affecting real people
[00:05:59] and that's a very
[00:06:00] lucky position to be in
[00:06:01] Very few products where you can do that
[00:06:03] Okay
[00:06:03] my like one question that I think can
[00:06:05] help people the most
[00:06:06] you guys have basically been using it the
[00:06:08] longest. You've been using personal assistants the longest
[00:06:11] I think as people started out
[00:06:13] some people have onboarded and slightly use it
[00:06:17] You ship like no tomorrow
[00:06:19] How has usage changed in the past six
[00:06:21] months?
[00:06:22] What should people do to be more ambitious?
[00:06:24] How have you two personally become power users?
[00:06:29] I think for me
[00:06:31] how I use GraphArt. So
[00:06:34] I think the trick for me is
[00:06:35] having a lot of connectors
[00:06:37] so I've connected Grok Bot to everything from
[00:06:40] the calendar to
[00:06:42] Google Sheets to
[00:06:44] my bank account to X money to
[00:06:46] X to
[00:06:48] everything you can think of and
[00:06:50] it's made my Grok Bot so powerful at
[00:06:53] grabbing all of the contacts that
[00:06:55] I would otherwise have to copy paste my
[00:06:57] agents
[00:06:59] and it can grab that for me proactively
[00:07:00] as well
[00:07:02] so you know I have like bots that
[00:07:03] will go off and look at
[00:07:05] things on X that it that it thinks
[00:07:07] that I should pay attention to
[00:07:09] so the connectors are definitely a really important
[00:07:11] part of how I use Grok Bot and then also Relatedly
[00:07:16] one thing that I've used
[00:07:17] a lot more is actually a Slack integration
[00:07:20] where you can add
[00:07:21] your bot to Slack
[00:07:23] And so I actually find myself talking to
[00:07:24] my bots a lot on Slack
[00:07:26] and that unlocks this new multiplayer capability
[00:07:30] where, you know, me and, like, Matt, for example
[00:07:32] or other colleagues can collaborate on a
[00:07:35] a Slack thread
[00:07:36] and we can talk to a bot and say
[00:07:37] "Hey, we, we're trying to build this feature
[00:07:39] You know, there's, you know, Matt has a good idea
[00:07:41] I have a good idea
[00:07:42] let's collaborate." we
[00:07:44] I think yesterday launched Cursor Projects multiplayer as well
[00:07:48] where you can have the same experience in Cursor
[00:07:50] and, of course, you can control Cursor Projects through Grok Bot
[00:07:54] So, I think the world is
[00:07:56] Grok Bot and friends are getting much more multiplayer
[00:07:59] and I feel like that's gonna be
[00:08:01] the next big thing
[00:08:03] for these assistants is putting them in more realistic contexts
[00:08:07] like they're not just hidden behind a desktop UI anymore
[00:08:10] They're
[00:08:10] they're kinda like an actual colleague that's
[00:08:12] living with you in Slack or
[00:08:14] Teams or whatever you use
[00:08:16] So I'm really excited about that
[00:08:18] Yeah. And
[00:08:19] I guess maybe
[00:08:20] just because everybody's at a different
[00:08:22] level in their experience with personal assistants
[00:08:24] what I like to tell people is like
[00:08:25] you can think about it as levels
[00:08:26] Like
[00:08:27] maybe you've never used a personal assistant before
[00:08:29] You want to see value immediately
[00:08:31] download Grok Bot, connect like three things
[00:08:33] Like maybe it's X
[00:08:34] Gmail, something you use for work
[00:08:36] Notion, Slack, whatever
[00:08:38] and then just ask it questions
[00:08:39] Questions that you would normally have to go
[00:08:41] oh, tab over to Gmail
[00:08:43] use the search there and not find what you're looking for
[00:08:45] right?
[00:08:46] this morning I was like
[00:08:47] oh, hey
[00:08:47] I bought these Nikes like last year
[00:08:48] I bought a pair of shoes
[00:08:50] I can't remember what size
[00:08:51] I can't remember where I ordered them from
[00:08:52] I don't even remember what model they were
[00:08:53] Can you just like find it for me?
[00:08:54] And it was just like in Gmail
[00:08:56] I tried to search the same thing in
[00:08:57] Gmail. I didn't find anything
[00:08:59] You know
[00:08:59] I got like a million unrelated things
[00:09:01] So like level one is just like Lauren said
[00:09:03] connect all this stuff and then just ask
[00:09:05] it questions
[00:09:07] when I, when I joined, Cursor and then SpaceX SI
[00:09:11] we had a early prototype version of Grok Bot
[00:09:14] and I used Is it for onboarding
[00:09:15] So my, I told, you know
[00:09:17] I told some people internally about this
[00:09:19] My goal was, I don't want to say
[00:09:20] I don't have to send any Slack messages to Lee
[00:09:22] Lee Robinson, who's my manager
[00:09:24] Shout out Lee
[00:09:25] And so I was like
[00:09:25] okay
[00:09:26] how many questions can I ask Grok Bot that
[00:09:28] I would otherwise have to go ask my
[00:09:29] coworkers?
[00:09:30] And if you connect all of your like
[00:09:31] knowledge bases to Grok Bot
[00:09:32] it turns out
[00:09:33] most of the stuff you can find in
[00:09:34] Slack and you don't have to bother people
[00:09:36] or bog them down
[00:09:37] So that's like level one
[00:09:38] And then I think level two is
[00:09:40] you introspect over the work that you're doing
[00:09:42] day to day
[00:09:43] And you think
[00:09:43] if I was going to hire someone to do this work
[00:09:46] could I hire a bot to do it?
[00:09:47] And now it's like your AI teammate
[00:09:49] And then maybe level three is like
[00:09:51] you have teams of bots that are doing things
[00:09:53] Like, oh, this bot is, you know, doing the, the, the
[00:09:55] the work of going and looking for feedback
[00:09:57] on
[00:09:57] X. And then it gets that feedback and
[00:09:58] it passes it off to this other bot
[00:10:00] that's kicking off cloud agents that I have
[00:10:01] set up in cursor multiplayer projects
[00:10:03] right? So you can think about it like levels
[00:10:05] but if you just want to get value right away
[00:10:07] just download it and connect stuff
[00:10:08] you know?
[00:10:09] Yeah I appreciate that you
[00:10:10] lay out the path for people right levels
[00:10:13] of adoption is really nice
[00:10:14] Lauren I you're famous for
[00:10:17] spamming a lot of tokens and
[00:10:19] and bots
[00:10:20] is there if there's a level four what
[00:10:21] would what would be level four
[00:10:23] four yeah
[00:10:26] I think level four maybe I guess you
[00:10:27] know people start talking about this idea of
[00:10:29] like a factory
[00:10:31] oh I don't I'm not a fan of
[00:10:31] the term necessarily although it's I think it's
[00:10:33] a useful shorthand to talk about
[00:10:37] to me it's like it's
[00:10:38] you know the idea is really like empowering
[00:10:40] your agents and bots to the degree where
[00:10:42] a lot of the things that you used
[00:10:44] to have to do
[00:10:44] by hand
[00:10:45] you can now have an agent do
[00:10:47] completely end to end
[00:10:49] And so I guess like the
[00:10:50] you know the ultimate
[00:10:51] you know the the
[00:10:53] the the ultimate destination perhaps is where
[00:10:56] for coding agents you know they can
[00:10:58] go all the way from ideation to writing
[00:11:00] the code to deploying it to monitoring it
[00:11:02] to fixing bugs and
[00:11:04] they do that automatically
[00:11:06] and then with bots right
[00:11:07] which is more of the personal assistant concept
[00:11:10] I think like the future is
[00:11:11] where you really actually see them as a
[00:11:14] colleague right you
[00:11:15] you might text them you might call them
[00:11:17] you know
[00:11:18] you might have a conversation with them
[00:11:20] they'll remember things about you
[00:11:22] I I think I think it's very exciting
[00:11:23] that we're
[00:11:24] building those capabilities into bot where it's really
[00:11:27] like a very capable colleague
[00:11:29] you know like a teammate coworker
[00:11:31] that you can have I mean
[00:11:33] yeah, it's
[00:11:33] it's nice to see the vision of the
[00:11:35] future and where these things go
[00:11:37] today you guys launched a bunch of stuff
[00:11:39] multiplayer agents, Slack and team, meeting participation, productivity
[00:11:43] shared learning, computer use safety, TLDR
[00:11:46] What's most exciting?
[00:11:47] meeting participation is a fun one
[00:11:49] Basically was a category of startups
[00:11:52] a few years ago
[00:11:54] still features that we like
[00:11:55] you know, there are companies built around this
[00:11:57] This is a, oh, by the way
[00:11:58] it can join your meetings
[00:11:59] It's not just a meeting recorder
[00:12:01] It's pulling context, it's studying and stuff like
[00:12:03] What's most exciting about
[00:12:05] what you guys shipped today?
[00:12:08] I think for me it's
[00:12:09] it comes back to the proactivity
[00:12:11] proactivity aspect of it
[00:12:13] where when you have your bots connected to
[00:12:16] lots of different things
[00:12:17] they have now the ability to
[00:12:20] you know, they're not crippled by a lack of information
[00:12:23] Like, in the same way that
[00:12:23] you know
[00:12:24] a human
[00:12:25] requires a lot of context and information to make good decisions
[00:12:28] when your bot has those tools
[00:12:30] and now, like, for example, they can join meetings
[00:12:33] they can grab that
[00:12:34] they can be more proactive
[00:12:35] they can actually grab information for you
[00:12:37] Like, if my bot knows I'm working on
[00:12:39] I don't know, performance, and it's attending a
[00:12:42] a meeting for me
[00:12:43] for online client stuff
[00:12:45] it can listen out
[00:12:46] like, oh, you know
[00:12:46] someone mentioned
[00:12:47] this idea they had for improving
[00:12:49] the perf of the product
[00:12:51] you know, while I wasn't able to attend the meeting
[00:12:53] like today I'm at AIE
[00:12:55] my bot's attending my meetings for me
[00:12:58] and, I can go back and
[00:13:00] and then now connect that to the rest of the
[00:13:02] rest of my work
[00:13:03] right? And so, you know, Grok Bot's actually making me more Active
[00:13:08] as well
[00:13:09] Yeah, I, I also, meetings are
[00:13:12] so Lauren loves productivity. I love the meeting feature
[00:13:14] just because like, okay, you're probably saying, Matt, like, there are a million meeting bots
[00:13:18] why should I have Grok Bot join my meetings?
[00:13:20] I already join meetings and like eight bots
[00:13:21] are in the waiting room
[00:13:22] right? Like, get the bots, you know, often it's like, annoying
[00:13:26] Here's a little, little, Easter egg for you
[00:13:28] Most people don't know that they can do
[00:13:29] this
[00:13:30] You can tell your bot
[00:13:31] if you make your bot avatar
[00:13:33] like an animated GIF or GIF
[00:13:35] I don't want to offend anybody
[00:13:37] It's GIF
[00:13:39] Wars in the chat
[00:13:41] if you set that as the bot avatar
[00:13:42] when it joins your meeting
[00:13:43] it'll have that avatar
[00:13:44] and it can be animated
[00:13:45] So that's like an Easter egg
[00:13:47] first of all, which I think is awesome
[00:13:48] So you can have
[00:13:49] I remember the first time Lauren
[00:13:50] Lauren demoed this, and I didn't know it was a feature
[00:13:52] and she had like some like katana thing
[00:13:54] it was like some sick anime thing in our
[00:13:58] in our meetings. So I was like
[00:13:59] okay, that's dope. Second, and probably more practical
[00:14:02] basically what you're getting here is just like
[00:14:04] your own meeting assistant
[00:14:06] because it's not just Meeting
[00:14:07] it's actually in the chat
[00:14:08] So you could be like
[00:14:09] you know, yo, what did, you know
[00:14:11] Lauren say on X last week?
[00:14:13] And let's go pull that in the meeting
[00:14:14] So if you had a podcast
[00:14:16] like we're in right now
[00:14:18] if you're like JRE
[00:14:18] like you have your own Jamie at all times
[00:14:20] it can just be like
[00:14:20] yo, let me go check
[00:14:22] Yeah
[00:14:22] Yo, can you pull this up?
[00:14:23] And maybe I'll name my meeting bot Jamie
[00:14:25] you know?
[00:14:25] So that's my favorite. I think it's so cool
[00:14:27] Yeah, I forgot. That's like a really cool feature
[00:14:28] Yeah, you can, you can, you can say like
[00:14:30] hey, Lauren's meeting bot, you know
[00:14:31] go do this thing and it'll respond in
[00:14:32] the chat
[00:14:33] So you connect all these plugins
[00:14:34] right?
[00:14:35] And now the bot just has access to all those things
[00:14:37] even in the chat
[00:14:38] Yeah
[00:14:39] I mean, you guys are shipping so much
[00:14:40] like
[00:14:41] how do you stay on top of what you're shipping?
[00:14:42] Like
[00:14:43] you just also read
[00:14:45] the blog posts like the rest of us?
[00:14:46] Like, I think we have a really healthy and very vigorous
[00:14:53] dogfooding culture in the company where we are constantly
[00:14:57] you know
[00:14:57] like early adopting power users of every feature
[00:15:01] so I think
[00:15:03] we often learn, I mean
[00:15:04] I often learn about features myself by just
[00:15:06] updating My internal build and like
[00:15:08] oh, what is this new thing?
[00:15:09] And then I go try it and then I find the
[00:15:12] the Slack channel that
[00:15:13] where they're collaborating on it and I go
[00:15:15] and give them feedback. Or I ask my bot
[00:15:16] hey, where, who, what is this feature?
[00:15:18] And it'll explain it to me
[00:15:20] but yeah, like the
[00:15:22] there's so many people contributing to Grok Bot now
[00:15:25] and the, the velocity is just only increasing
[00:15:28] we try to have a very
[00:15:31] I want to say like disciplined approach to product development where
[00:15:34] you know, in, on my talk
[00:15:35] I said that we shipped eleven thousand pull
[00:15:37] requests last month
[00:15:38] That does not mean we have eleven thousand
[00:15:40] new features
[00:15:41] In fact
[00:15:41] only maybe like
[00:15:42] less than twenty percent of those PRs go
[00:15:44] to new features
[00:15:45] The rest of it goes to
[00:15:47] polishing, you know, fixing bugs, making the, the application more reliable
[00:15:51] faster, more performant
[00:15:54] so I think yeah
[00:15:56] that part of teams
[00:15:58] you know having good taste and judgement hasn't
[00:16:00] really gone away
[00:16:02] but
[00:16:03] yeah it's it's very fun when you work
[00:16:04] on a team like that
[00:16:05] While we're bringing up your talk I just
[00:16:07] want to compliment you on the
[00:16:08] framing pattern I I love the
[00:16:10] style and art of giving talks
[00:16:12] not just the content the content is
[00:16:13] obviously important but
[00:16:15] you know starting off with saying like your
[00:16:17] code is slop except mine and then
[00:16:18] kind of inverting it towards the end yeah
[00:16:20] genius
[00:16:21] I don't know how you do it
[00:16:22] yeah genius
[00:16:23] yeah actually
[00:16:24] Grok Bot helped me come up with the title
[00:16:25] I was brainstorming I was like what do
[00:16:27] type this stuff and then and then I
[00:16:29] was like
[00:16:30] because you were emailing me like what is
[00:16:31] the title of your talk and I'm like
[00:16:32] I don't know
[00:16:33] so
[00:16:33] I was like I pointed Grok Bot to all
[00:16:35] my ex posts and
[00:16:36] come up with a talk title for me
[00:16:38] yeah and it came up with that
[00:16:40] I was actually expecting you to do more
[00:16:41] pstack stuff
[00:16:43] but
[00:16:43] I like that you were sort of high
[00:16:45] level
[00:16:45] about it like because not everyone is going
[00:16:47] to
[00:16:48] yeah I think the thing about pstack so
[00:16:50] I do talk a lot about pstack on
[00:16:52] X but I actually feel that in the long term
[00:16:56] that skill plugin's gonna shrink and shrink and
[00:16:59] Maybe I'll even delete skills because the models
[00:17:01] just get more capable
[00:17:03] But I think where
[00:17:04] you know, I've, we've spent a lot of our time is
[00:17:06] like
[00:17:07] actually reading some of the code and thinking about our architecture
[00:17:10] and that's kinda why we're able to move so fast
[00:17:14] so, while I do like vStack
[00:17:16] of course, you know, you don't have to use it
[00:17:19] and I think models will get smarter and
[00:17:21] But if you do
[00:17:22] yeah, there's some, like, there's some cool skills in there
[00:17:25] one of my favorite skills now is this
[00:17:27] one I added called In Your Own Words
[00:17:29] It's a very, very short skill, like
[00:17:30] one sentence
[00:17:31] but it tells the agent to just
[00:17:33] repeat what you said back to you
[00:17:35] but in the agent's own words
[00:17:37] And, because I think that agents are getting so
[00:17:41] so capable, and they can, like
[00:17:42] print out great code by default
[00:17:45] the bottleneck has really become intent
[00:17:47] does the agent actually understand what you said
[00:17:49] and is it building the right thing
[00:17:51] so I use this skill a lot
[00:17:53] and say like do you did you actually
[00:17:55] understand what I said like when I say
[00:17:56] I wanna do this thing
[00:17:58] also sometimes I lack the vocabulary
[00:18:00] like you know I was making a game
[00:18:01] recently and
[00:18:03] I was trying to make some music
[00:18:04] and I have no music background
[00:18:06] so
[00:18:06] I I I use this skill a lot
[00:18:08] to like hey can you
[00:18:09] can you you know give me some
[00:18:10] Give me some short clips
[00:18:11] Give me, you know
[00:18:12] repeat things in your own words so I
[00:18:13] can actually verify that you're doing the right
[00:18:15] thing that I want
[00:18:16] I think this is one of the most
[00:18:17] like
[00:18:18] underrated
[00:18:19] top one tip that you can give people
[00:18:21] about coding agents
[00:18:22] Like, now that models will go off and work for hours
[00:18:26] days
[00:18:27] you really want to have a chat with
[00:18:28] it. Does it understand what you want?
[00:18:30] The best cases are where
[00:18:32] it helps you concretely understand your idea
[00:18:36] understand things that you probably wouldn't have thought
[00:18:38] about
[00:18:39] Here are things that we should probably think
[00:18:40] about that you're not thinking about
[00:18:42] And then, you know
[00:18:43] once you have a great prompt and you're
[00:18:45] like, in sync
[00:18:46] you shoot it off and send it off
[00:18:47] Yeah, and I, you know
[00:18:48] I think this is interesting cause it ties
[00:18:50] back to a larger point that I get quite often
[00:18:52] which is, like, people asking, well
[00:18:54] should I learn how to code?
[00:18:55] should I learn this new thing?
[00:18:57] Is this, like, completely obsolete because of agents?
[00:19:00] and most of the time
[00:19:02] it's kind of like
[00:19:02] well, the things you can learn
[00:19:04] you can learn much faster
[00:19:05] And what Lauren just described
[00:19:06] which is, like, you have to speak the language
[00:19:08] whether that's music or it's code or it's video
[00:19:10] You know, like
[00:19:11] I make a lot of video
[00:19:12] If I didn't know what an easing curve was
[00:19:14] and I wanted my agent to do some animations for me
[00:19:15] I'm going to have a bad time trying
[00:19:17] to explain the animations that I want
[00:19:18] Like, how do I say
[00:19:18] I want the thing to move kind of like this
[00:19:20] and it starts fast and goes slow
[00:19:21] or I could just say exponential easing
[00:19:23] right?
[00:19:23] But the way you learn those terms is
[00:19:25] by actually communicating with the agents
[00:19:27] the same way you learn how to write
[00:19:28] code
[00:19:29] And so if you use skills
[00:19:30] you know, and plugins like, like Lawrence
[00:19:32] you can start to introspect and actually just
[00:19:34] be curious
[00:19:35] And at the end of the day
[00:19:35] I think that
[00:19:36] that's like what engineering is about
[00:19:37] It's about being conscientious and curious and asking questions
[00:19:40] Yeah, I'll just shout out
[00:19:41] for Matt's live streams
[00:19:43] which are very, I love it
[00:19:44] I think they're not live streams
[00:19:46] They're not live streams. But I turn around
[00:19:47] in under 24 hours. That's my
[00:19:49] that's my. Right. And so
[00:19:50] they're all obviously edited by Grok
[00:19:53] and you, you have like, you know
[00:19:54] things that you put in the background
[00:19:56] Easter eggs that I'll just tell people exist
[00:19:58] so they can go and look out for
[00:19:59] it
[00:19:59] Right. They're all like sort of
[00:20:01] really cool. Do you have
[00:20:03] skills that you like? you know
[00:20:05] is basically Lauren the internal skill influencer or
[00:20:07] she's just the most prominent one of many
[00:20:09] many people that. All have their own stacks
[00:20:11] Is there an M stack?
[00:20:12] Well, so
[00:20:13] first I'll say
[00:20:14] I'm a massive fan of Lawrence and I
[00:20:16] use pstack all the time
[00:20:18] Okay. You don't have to say that
[00:20:19] You can be honest. Well
[00:20:20] I'm not lying
[00:20:22] If it was, untrue, I would say so
[00:20:25] I wouldn't say it
[00:20:25] but
[00:20:26] what I've noticed in pstack is that
[00:20:28] a lot of the same ideas that
[00:20:30] I have inherently
[00:20:31] there's already a skill for it
[00:20:32] And so rather than me reinventing the wheel
[00:20:34] and rewriting my own skills
[00:20:35] often I can rely on pstack
[00:20:37] Good, examples are like there are these principles
[00:20:39] So
[00:20:40] you're going to have to correct me on
[00:20:41] the names because like I
[00:20:42] I also, I use, I use autocomplete
[00:20:44] There's like attack the premise
[00:20:45] right? Oh, yeah
[00:20:47] and there's like, you know
[00:20:49] everything that you could think about is like
[00:20:50] oh, is this model just
[00:20:52] patchworking the solution or is it thinking
[00:20:55] about the problem behind the problem?
[00:20:56] Like, okay
[00:20:56] I want the agent to be a bit more practical
[00:20:58] right? So I use a lot of that
[00:20:59] stuff for writing code
[00:21:00] And then within that
[00:21:02] often I'm making video
[00:21:03] I have my own skills for that
[00:21:05] So one thing I'm big on
[00:21:06] I gave a, a talk at Vercel Ship
[00:21:08] shout out to the Vercel Ship team
[00:21:10] about Engineering the Slack UI
[00:21:11] so basically turning the entire UI into React
[00:21:14] so that I could make videos of Slack
[00:21:16] And the way I did that was I
[00:21:17] gave a cursor cloud agent a dev box
[00:21:18] and spun up Slack
[00:21:20] and then
[00:21:20] I bootstrapped a skill for extracting the UI
[00:21:23] So it's like, okay
[00:21:23] well first I talk through an agent that does the thing
[00:21:27] and it worked, and then I
[00:21:28] this is a big idea of Lauren's
[00:21:29] okay, well if an agent can do it
[00:21:31] how do I abstract that up another level
[00:21:33] so that an agent could just do that
[00:21:34] process again for any UI?
[00:21:36] So
[00:21:37] in that way I started to accumulate a
[00:21:38] library of these skills
[00:21:39] and like Lauren says
[00:21:40] it's like every model generation
[00:21:42] you just need to tear them down or
[00:21:44] remove them because often
[00:21:45] you know, like, you just end up with too many skills
[00:21:48] they become obsolete
[00:21:49] then you're just piping all this random stuff
[00:21:51] into context and Shout out
[00:21:53] please protect the context like you have to
[00:21:56] she's laughing as I actually read the skills and stuff
[00:21:58] but
[00:22:00] you have to like
[00:22:01] really
[00:22:02] know
[00:22:03] what's going into a skill and make sure
[00:22:04] it's not slop and that you're getting
[00:22:05] good outputs
[00:22:06] It's
[00:22:07] not very well known that actually there's a
[00:22:09] kind of a practical limit on the number
[00:22:10] of skills that you should have
[00:22:11] Yeah. Because if you start having too many skills
[00:22:15] they all split the context
[00:22:16] and like literally down to the description level
[00:22:19] And so
[00:22:20] then you'll just get randomly cut off
[00:22:23] in your description. I don't know if people know that
[00:22:24] Well, it's like, you know
[00:22:25] what is it, how does a skill work?
[00:22:26] Well, it's like, okay
[00:22:27] the name and description is in the context
[00:22:29] Yeah
[00:22:30] if you have some janky description and name on your skills
[00:22:33] you're going to be like
[00:22:34] just totally misguiding your agent
[00:22:35] But there's also like a sort of
[00:22:37] spooky action where it's not sort of isolated
[00:22:40] The existence of another skill can impact your skill
[00:22:43] Oh, interesting
[00:22:45] If it starts to at least overflow the context window
[00:22:48] which it can do
[00:22:49] So like I think the practical
[00:22:51] hundred skills is like the absolute max
[00:22:53] Oh interesting
[00:22:54] I I don't know if Lauren
[00:22:55] is definitely you're agreeing to
[00:22:57] I no I totally agree and that's why
[00:22:58] for pstack
[00:22:59] all of the skills actually have this front
[00:23:01] matter field called disable model invocation
[00:23:04] and most harnesses
[00:23:06] if not all will respect that and
[00:23:08] basically what that
[00:23:08] what that does is it tells the harness
[00:23:11] do not
[00:23:12] auto inject that description into the
[00:23:15] agent's context window like the default context window
[00:23:18] so it's more opt in
[00:23:20] right because I'm yeah very aware of this
[00:23:22] problem of you know you have
[00:23:23] too much context pollution
[00:23:25] pollution from just random
[00:23:27] skills that aren't that should not be
[00:23:29] applied to every conversation right yeah so
[00:23:32] I think like the way that Lauren uses
[00:23:34] skills a lot of it is like a
[00:23:35] macro expand like
[00:23:36] like pull this in only when I really
[00:23:38] intentionally call for it
[00:23:39] whereas I think the original design of skills
[00:23:41] you are supposed to be like kind of
[00:23:42] Like ephemeral ambience always on
[00:23:45] and like you usually don't want that
[00:23:48] for a lot of things
[00:23:49] Yeah. Usually don't want that and then
[00:23:51] the other thing I try to do is
[00:23:52] keep the body
[00:23:53] like relatively short and use
[00:23:54] the
[00:23:55] you know assets and references and whatnot
[00:23:57] just because I feel like a lot of
[00:23:58] V1 skills were just you know the body
[00:24:00] would be like ten thousand words and you're
[00:24:01] like what
[00:24:02] on earth is going on with this thing
[00:24:03] so. Yeah
[00:24:04] How deeply do you guys
[00:24:05] read skills that you write go through the
[00:24:07] process of creating them like I think I
[00:24:09] do a lot of. That reads more than
[00:24:10] Lauren. Yeah I I do a lot of
[00:24:14] you know
[00:24:15] I have
[00:24:16] done this task five or six times
[00:24:19] look at previous sessions look at context
[00:24:21] work with me chat with me through it
[00:24:23] on the other extreme there's like
[00:24:25] microsoft research has like skill opt it's gradient
[00:24:28] descent to optimize the optimal
[00:24:30] way to write a skill and like they
[00:24:32] have research papers on this there's like
[00:24:34] different extremes of just
[00:24:36] I want this skill done
[00:24:37] I have never done it before
[00:24:39] I want to start off as a skill
[00:24:40] It works for some people
[00:24:42] There's also, you know, I've tested through this
[00:24:44] read through it
[00:24:45] and then, you know, Matt, Matt reads skillful
[00:24:48] I'm glad I'm getting this reputation
[00:24:50] This guy's over here reading skills
[00:24:52] This guy reads
[00:24:55] No, no, but Lauren also reads
[00:24:57] Lauren reads more than I do
[00:24:58] This is very well read
[00:25:00] I mean, yeah, I think
[00:25:03] I think you touch on a lot of really good points
[00:25:07] For me, I like to think of
[00:25:09] like, for example, pstack, like
[00:25:12] a lot of these skills are just
[00:25:14] kind of like saved prompts
[00:25:15] and they just kind of like save me
[00:25:17] the typing. I mean
[00:25:18] the 10,000 word typing
[00:25:20] too. But when I started
[00:25:21] they were definitely much more about the how
[00:25:23] right? When agents or models were not that
[00:25:25] as capable, then you might have more instructions
[00:25:28] like, hey, first you got to do this thing
[00:25:29] then you got to run this command
[00:25:31] and like, you know, blah, blah, blah
[00:25:33] But yeah I think as
[00:25:34] models and capabilities get more
[00:25:37] advanced and and more capable
[00:25:40] the what
[00:25:42] needs to go into the skill can really
[00:25:43] shrink
[00:25:44] but I think there is a
[00:25:46] a difference as well of like
[00:25:47] a skill that is
[00:25:48] easy to read for a human doesn't necessarily
[00:25:50] translate to better performance for an agent
[00:25:53] so I think from that perspective if you're
[00:25:55] like a true power user of skills and
[00:25:57] you want to use them
[00:25:58] in a very objective way
[00:26:00] then yeah you can go down this rabbit
[00:26:02] hole of doing like
[00:26:03] evals ablation studies you know like there's all
[00:26:05] this
[00:26:07] or not kind of but the
[00:26:09] soup of
[00:26:10] words that you can get into
[00:26:12] really understand whether or not
[00:26:14] the skills actually making a difference to your
[00:26:16] agent setup
[00:26:18] and I think for yeah if you're doing
[00:26:20] if if this is like a skill that's
[00:26:21] always used then maybe you want to do
[00:26:23] stuff like that but if it's a simple
[00:26:25] safe prompt for like you know
[00:26:26] maths preferences to
[00:26:27] edit his video like you don't really need
[00:26:29] to eval that too much as long as
[00:26:31] you know the
[00:26:32] the result I should show you some of
[00:26:33] the stuff I'm doing with editing video I
[00:26:34] mean it's it's all but yeah for a
[00:26:36] PC
[00:26:36] I do eval my skills as well
[00:26:38] I was just gonna say usually what I
[00:26:39] do is I start
[00:26:41] making the skill like the agent might be
[00:26:42] writing it and then I will say
[00:26:45] Seek there's like like okay how do we
[00:26:47] verify
[00:26:47] you know like this is a successful skill
[00:26:49] like I want some outcome
[00:26:50] and then I also want some efficiency
[00:26:52] so how do we reduce the tokens and
[00:26:53] then I'll pass it off to pstack
[00:26:54] and be like okay take this thing
[00:26:56] and make it more efficient for yourself
[00:26:58] and like the AI pstack has this
[00:26:59] like eval playbook as well where it will
[00:27:01] run
[00:27:02] it will work with you to build a
[00:27:04] rubric
[00:27:05] and then
[00:27:05] uses LLMs as a judge to actually run
[00:27:07] and run some evals and
[00:27:09] it also will cross compare with
[00:27:12] a judge from a different model family
[00:27:14] from from the first from the parent
[00:27:16] because what I actually found was that
[00:27:19] models tend to favor
[00:27:20] responses from their own family
[00:27:22] so when you combine that with like a
[00:27:24] more like an adversarial model then you can
[00:27:25] get a bit more less biased results
[00:27:28] Yeah
[00:27:29] models that
[00:27:30] skills that call other models I think actually
[00:27:31] kind of underrated
[00:27:33] even as for like a council skill
[00:27:35] which is pretty popular
[00:27:37] yeah
[00:27:38] I I mean
[00:27:38] I think there's a lot of
[00:27:39] really cool things there
[00:27:40] I I would say
[00:27:41] I'm actually kind of
[00:27:42] somewhat exploring ideas around
[00:27:45] if there was like a next gen of
[00:27:46] skills
[00:27:47] that
[00:27:47] shipped more things with it it was
[00:27:49] a bit more opinionated
[00:27:50] what would that look like
[00:27:52] I don't know yet
[00:27:54] so for example
[00:27:55] one thing I do is I ship skills
[00:27:56] with code with
[00:27:58] and some part of it is like
[00:28:00] it's just sample code you can copy paste
[00:28:02] or adapt whatever
[00:28:03] but some part of it actually maybe should
[00:28:04] be running code
[00:28:06] some part of it maybe should be
[00:28:07] logs
[00:28:08] of invocation and every time you invoke a
[00:28:10] skill that skill stores its own logs
[00:28:14] would that be interesting you know
[00:28:16] I I
[00:28:16] I feel like there's more to do here
[00:28:18] that improves memory
[00:28:20] because effectively
[00:28:21] where some of us are trying to use
[00:28:22] skills as memory
[00:28:24] and like
[00:28:25] I don't know if it's like well designed
[00:28:26] for that
[00:28:28] I agree I think I think skills are
[00:28:30] a very useful but very
[00:28:32] basic primitive right now
[00:28:34] and it'll be really interesting to see what
[00:28:35] you come up with in others
[00:28:36] Have you tried like you know
[00:28:38] if you coded something
[00:28:39] and you had a bug
[00:28:41] you're like well hey skill like
[00:28:43] can you make a note of this
[00:28:45] real bug that I've experienced and try not
[00:28:47] to ever ever repeat it again
[00:28:49] what you end up with is you just
[00:28:50] have a list of bugs
[00:28:51] and actually that's a really bad skill
[00:28:53] yeah hundred percent I feel like it's
[00:28:56] overfitting I call that overfitting
[00:28:57] yeah but but like those those are model
[00:28:59] bugs that I really I don't want them
[00:29:00] to repeat again and next time my next
[00:29:01] project I
[00:29:02] I want to invoke that skill and just
[00:29:03] not have it happen
[00:29:05] yeah so that I think that
[00:29:06] you're touching on
[00:29:07] a really good point about like how I
[00:29:09] thought about and designed the PSEC where
[00:29:11] you know like Matt was saying there's a
[00:29:12] bunch of these like principle skills
[00:29:15] where it's really more about
[00:29:17] I don't know how to describe it
[00:29:18] It's like distilling
[00:29:20] distilling down the lesson to a core
[00:29:23] immutable principle of how to be a good engineer
[00:29:27] You know, like for example, like attack the premise
[00:29:29] right? Where, which, which talks about
[00:29:32] you know
[00:29:32] if you're butting your head against trying to solve a problem
[00:29:35] then you should start to question the premise
[00:29:36] the, the actual, you know, the
[00:29:38] the circumstance of what you're trying to
[00:29:40] to solve and not just assume
[00:29:41] make, not just assume that the assumptions you had are true
[00:29:45] right? Go back and actually attack those things
[00:29:48] That's not some, that's not like
[00:29:49] that's more high level
[00:29:52] and it's not like the
[00:29:53] what I was saying with the overfitting
[00:29:54] where you start
[00:29:55] listing the very concrete accidents that did happen
[00:29:59] You can start there
[00:30:00] but then I try to extract it into something higher level
[00:30:03] and I feel like over time
[00:30:05] I expect pstack to
[00:30:06] kind of disintegrate more into just these principle
[00:30:09] skills that just teach the agent how to
[00:30:11] and maybe even at some point I can
[00:30:12] just delete them because the agents will do
[00:30:13] them by default
[00:30:15] So I actually think like maybe Psec will
[00:30:16] be the disappearing
[00:30:18] plug in you know in in two years
[00:30:20] or one year there'll be
[00:30:21] no more there's no more Psec
[00:30:22] just use Grok Bot
[00:30:23] I I think that's a weird
[00:30:25] Job of AI engineers
[00:30:27] or harness engineers or whatever it is we
[00:30:29] call this job
[00:30:30] which is you're you're kind of
[00:30:32] doing the
[00:30:33] the stuff that hasn't been trained into the
[00:30:34] model yet right
[00:30:35] because if it was trained into the model
[00:30:36] you can just have a super thin layer
[00:30:38] like use pi right
[00:30:39] use pi and that's it but like
[00:30:41] all the system prompt stuff is just bug
[00:30:43] fixes and all the skill stuff is just
[00:30:44] bug fixes
[00:30:46] because the model doesn't do it yet
[00:30:48] I agree
[00:30:49] and then you're just
[00:30:50] removing things as the models get better yeah
[00:30:52] I think at some level there's also like
[00:30:54] tailoring
[00:30:55] models to be good at certain things for
[00:30:58] example you ship multiplayer teammates with Grok Bot
[00:31:02] this seems like you know it's not just
[00:31:03] system prompts not just skills
[00:31:06] I'll let you guys explain it but it
[00:31:08] seems interesting to me right it's not just
[00:31:10] join meetings it's also learning from other people
[00:31:12] in in work right so
[00:31:14] a bot I create will
[00:31:16] learn from my coworkers using it in slack
[00:31:18] and stuff so
[00:31:20] There's a way to
[00:31:22] create a product for that that's like
[00:31:24] the model can be great
[00:31:25] a year from now
[00:31:27] but it does need some guidance towards
[00:31:30] how to behave in this setting that's different
[00:31:31] than others right?
[00:31:34] Yeah I think I think the the
[00:31:36] one of our colleagues Jediah did a talk
[00:31:38] on this
[00:31:39] about how the harness at AIE new
[00:31:42] but
[00:31:42] yeah I think I think you're touching on
[00:31:44] a good point I think that the harness
[00:31:45] is carrying
[00:31:46] the model a little bit right now
[00:31:48] I think
[00:31:49] maybe six months to a year
[00:31:52] the harness will will maybe like shrink more
[00:31:53] and more
[00:31:54] but I I do think there's also like
[00:31:56] maybe new
[00:31:58] experiences and new products and new
[00:32:00] ideas that
[00:32:01] maybe aren't captured in the weights yet that
[00:32:03] will you might still want to have custom
[00:32:04] a custom harness for
[00:32:07] so I think yeah it's it's a very
[00:32:08] interesting space
[00:32:10] Well I mean I think that
[00:32:12] maybe this is a great example of like
[00:32:13] how many multiplayer interactions like all of these
[00:32:15] sort of weird knowledge work tasks that Grok Bot
[00:32:18] is starting to to tackle
[00:32:20] how much of that has really been observed
[00:32:22] before
[00:32:23] I'm not sure but I mean
[00:32:24] I guess you know if you if you
[00:32:25] believe in
[00:32:26] in general intelligence then and the bitter lesson
[00:32:28] then I guess
[00:32:29] at some point the models will just
[00:32:32] learn or
[00:32:33] generalize their knowledge enough that they can actually
[00:32:35] adapt to these situations. Yeah
[00:32:37] Yeah for the most part they kind of
[00:32:38] do
[00:32:39] As a user I find it a bit
[00:32:41] overwhelming
[00:32:42] and confusing
[00:32:42] and then I'm I'm over here like I
[00:32:44] can barely get two
[00:32:45] bots to talk to each other and
[00:32:47] be coherent right
[00:32:48] What what is like a
[00:32:49] where are we at?
[00:32:50] Also first shout out Lance that was a
[00:32:52] cool article. Yeah
[00:32:56] what
[00:32:56] you you have like four or five you
[00:32:58] have ten twenty?
[00:32:59] Like my bots
[00:33:00] I I mean I have
[00:33:01] ten or fifteen
[00:33:04] And they all talk to each other they
[00:33:05] are autonomous people okay yeah
[00:33:08] so I do want to establish that that
[00:33:09] is the level
[00:33:10] that's maybe your your peak
[00:33:12] and so maybe
[00:33:13] people are like fifty percent of peak
[00:33:14] right right right I mean it's it's also
[00:33:16] quite hard because agents do not
[00:33:19] or at least models do not
[00:33:21] actually this is an interesting thing but models
[00:33:23] do not
[00:33:23] understand identity very well at the moment
[00:33:26] so one of the things that
[00:33:27] that trips them up in like a multiplayer
[00:33:29] context is like who is talking
[00:33:32] and they also don't seem to understand like
[00:33:34] social cue
[00:33:35] so if like you know
[00:33:36] if like like
[00:33:38] if you know like
[00:33:40] some big shot was in our chat in
[00:33:41] our project chat and maybe we should listen
[00:33:43] more to the head of product
[00:33:45] right versus you know lauren who is
[00:33:47] you know vibe just talking talking nonsense
[00:33:51] so it doesn't really pick up on those
[00:33:53] social cues that humans would otherwise do
[00:33:56] so I think there are some parts there
[00:33:57] where maybe the harness
[00:33:58] has to come into play to help
[00:34:00] you know teach it what that even means
[00:34:02] like into to an agent
[00:34:03] But maybe over time again like the models
[00:34:05] get smarter and smarter and they'll just
[00:34:07] generalize their knowledge and somehow
[00:34:09] understand how humans collaborate
[00:34:12] then we don't need that hardness anymore but
[00:34:14] yeah as of right now I do think
[00:34:15] the identity part is quite tricky
[00:34:18] but I do
[00:34:19] we have had some examples where
[00:34:21] because
[00:34:22] every bot can be added to slack
[00:34:23] or every Grok Bot So we have
[00:34:26] our bots are also collaborating with each other
[00:34:29] so like my bot talks to like
[00:34:31] Ian Ian's bot for example and then I
[00:34:33] I tell like hey go chat with Ian's
[00:34:34] bot and figure this out and come back
[00:34:36] to us with a P P R
[00:34:37] and and so we collaborate in that sense
[00:34:40] it's it's okay how it works
[00:34:43] could be better but I think it's
[00:34:44] a sign of things to come where
[00:34:46] again you know like a bot
[00:34:48] agent is like a
[00:34:49] like a true co-worker like a
[00:34:51] like you think of them almost like a
[00:34:52] a virtual person
[00:34:54] I don't think we're quite there yet
[00:34:55] but
[00:34:56] I think in six months or a year
[00:34:57] you can certainly see like
[00:34:59] you know I'll start to give I'll start
[00:35:01] to anthropomorphize my bot more and be like
[00:35:04] you know like a
[00:35:05] potato over there you know it's like I
[00:35:06] start to think of them more like a
[00:35:07] person Yeah
[00:35:10] It's an interesting mix. I feel like there's
[00:35:11] a lot of people that are still single
[00:35:13] but as my, you know, this is my like EA
[00:35:17] my person, whatever
[00:35:18] Yes, get health stuff, work stuff, and it's like, oh
[00:35:21] I would like this little health thing
[00:35:22] and now you're having your like fitness coach write code
[00:35:25] just cause you know
[00:35:26] you kinda can
[00:35:27] It works
[00:35:28] It's, it's interesting how people do it
[00:35:29] That is the most AGI version
[00:35:31] right? Like some kind of crossover where you
[00:35:33] you have a full perspective for your whole
[00:35:35] life
[00:35:35] I think it's very open for discussion
[00:35:38] right? Like, do you have experts?
[00:35:39] Do you have one for your life?
[00:35:41] Do you, like if you can have more
[00:35:42] do you want more?
[00:35:43] You're probably never gonna manage a hundred or
[00:35:45] a thousand employees of yourself
[00:35:47] but like, you know, do you need more?
[00:35:49] I think, I think people will see what fits
[00:35:51] right?
[00:35:52] the, the fun question on this
[00:35:53] or I guess everyone is
[00:35:55] you guys dog food Grok bought the most
[00:35:59] Millions of people also use it
[00:36:01] Any interesting use cases
[00:36:03] stuff that surprised you that people have done with Grok Bot that
[00:36:06] you know, that people should look at to be like
[00:36:09] okay, I could do something more ambitious
[00:36:10] Any, anything that stands out?
[00:36:13] I think for me
[00:36:14] well, you know, because I'm an engineer
[00:36:17] so obviously my use cases for Grok Bot are
[00:36:19] very engineering oriented
[00:36:21] But I think the thing that's
[00:36:23] surprised me the most is like how much
[00:36:25] like when we first
[00:36:26] started working on GraphPad
[00:36:28] it actually felt like
[00:36:29] the iPhone moment
[00:36:30] for people who are not engineers
[00:36:33] you know
[00:36:33] like in the in the sense of
[00:36:36] we used cursor a lot you know we
[00:36:37] we knew we knew the power of
[00:36:39] doing agentic coding and
[00:36:40] you know all the
[00:36:41] token maxing that I do
[00:36:43] but like our our colleagues in like GTM
[00:36:46] or
[00:36:47] I don't know like accounting
[00:36:49] did not have that same experience
[00:36:51] and when we saw like how their eyes
[00:36:53] lit up and you know they started
[00:36:55] this is actually very interesting
[00:36:57] not a slight on anyone but really it's
[00:36:58] actually quite hard to automate the work that
[00:37:00] you do and
[00:37:01] not it's it's actually a skill
[00:37:02] to translate the work that you do every
[00:37:04] day into automation
[00:37:06] and I think GraphPad has given us the
[00:37:08] most
[00:37:08] like natural form factor for that where you
[00:37:10] just talk with an agent
[00:37:12] it's like for many people it's like their
[00:37:13] first agent that they've used
[00:37:16] to do non coding work
[00:37:18] So
[00:37:18] for me that's the part that brings me
[00:37:19] the most joy is that you know like
[00:37:21] we're truly bringing
[00:37:23] A I and or S I
[00:37:25] I guess to
[00:37:27] to the masses and you know helping them
[00:37:29] with
[00:37:29] their work right people actually can start to
[00:37:32] see that
[00:37:33] these things can
[00:37:34] help make their lives better help their work
[00:37:36] and lives better yeah
[00:37:39] I love I love that
[00:37:40] and I I mean
[00:37:41] obviously I talk to a lot of people
[00:37:43] I think
[00:37:43] I love
[00:37:44] like very tactical like pragmatic use cases
[00:37:47] and so just to hear like I'll go
[00:37:49] out I'll talk to
[00:37:50] shout out Matthew Berman big big friend of
[00:37:52] of our show and and
[00:37:53] and A I E I believe
[00:37:54] and he's like yeah you know just like
[00:37:56] it looks at
[00:37:57] my email and my wife's email and like
[00:37:59] adjusts our calendar and
[00:38:01] we just don't have to worry about all
[00:38:02] the stuff we worried about like with our
[00:38:03] kid and their crazy school schedule or like
[00:38:05] the emails we get from
[00:38:06] the school district that are super hard to
[00:38:08] read and all this other stuff and I'm
[00:38:09] like yeah like that's
[00:38:10] just kind of mundane part of being an
[00:38:11] adult and like having a family that just
[00:38:13] bogs down the rest of life and it
[00:38:14] can alleviate those things or like
[00:38:17] you know
[00:38:19] had a flight that got delayed and I
[00:38:21] car to pick me up from the airport
[00:38:22] Everybody hates like flight examples
[00:38:23] Okay, whatever. I'm not like
[00:38:24] I'm not in touch or whatever
[00:38:26] But like, hey, Matt
[00:38:27] you forgot to reschedule the car that was
[00:38:28] going to pick you up
[00:38:29] And like, that would have been really annoying when I landed
[00:38:31] etc.
[00:38:32] So I really love that stuff
[00:38:34] And I think it's really amazing to see like
[00:38:35] oh, okay, people in the wild
[00:38:37] just like normal people
[00:38:38] are getting really amazing use out of Grok Bot
[00:38:41] And then so are engineers
[00:38:43] right? Like if you go on X
[00:38:45] I see this pattern emerging more and more
[00:38:46] where engineers are just using it like any other personal assistant
[00:38:49] sort of like an orchestrator of like
[00:38:51] oh
[00:38:51] I have my skills lined up in these
[00:38:53] cloud agents. And then Grok Bot is just kicking
[00:38:55] those skills off for me or orchestrating or
[00:38:57] pulling from different parts of context and directing
[00:38:59] to these more like heavyweight harnesses
[00:39:01] We talk about, you know
[00:39:02] Grok Bot being a bit more of a lightweight
[00:39:03] harness. So it's really interesting to see the dichotomy of like
[00:39:07] yes, like someone can use Grok Bot to manage their family
[00:39:10] their business. The story I love to tell
[00:39:11] is like my local coffee shop
[00:39:14] the owners are super
[00:39:15] super, you know, heavy Grokies
[00:39:17] And he uses Grok Bot to help run his coffee shop
[00:39:19] and that's like outstanding
[00:39:21] But then also like engineers
[00:39:23] I have a lot of respect
[00:39:24] and when I start seeing people on like on X
[00:39:26] like really respected engineers using the product
[00:39:28] it's a testament to how good Lauren and the team are
[00:39:31] because like they appreciate it
[00:39:32] it's high quality software
[00:39:34] and engineers wouldn't use it if it didn't
[00:39:35] get stuff done. You know
[00:39:36] it's just like, I know
[00:39:37] if I see an engineer using something
[00:39:39] it's like, you know, they don't have time
[00:39:40] they're going to build their own thing if
[00:39:41] they don't like it
[00:39:42] right? So
[00:39:43] Yeah
[00:39:44] I also want to like
[00:39:45] on that note, I think like shout out to Claire Vo
[00:39:47] who has this really cool bot
[00:39:50] template that she shared called TradBot
[00:39:52] Don't know if you've heard of it
[00:39:54] but it basically helps her run her family
[00:39:57] It helps her create like these newsletters that
[00:40:00] you know, talk about like her kids
[00:40:02] how they're doing in school
[00:40:04] when, who should pick, who should pick them up from daycare
[00:40:06] blah, blah, blah
[00:40:07] Like
[00:40:08] Yeah I think
[00:40:09] I think that's where you know
[00:40:11] the concept of
[00:40:12] an agent helping you with your life and
[00:40:14] work is very new for
[00:40:16] a lot of
[00:40:17] the world
[00:40:18] right as for us in the AIE space
[00:40:20] like we are super
[00:40:22] you know at the frontier and
[00:40:23] trying out all these
[00:40:25] we're we're so far ahead
[00:40:26] and there's a long tail of people who
[00:40:28] are
[00:40:29] you know not caught up to
[00:40:31] the latest of what agents can do and
[00:40:33] I think as a
[00:40:34] as an industry like we really
[00:40:36] owe it to ourselves to actually bring people
[00:40:38] along
[00:40:39] right because people have a lot of maybe
[00:40:41] misconceptions about artificial intelligence
[00:40:43] and you know when they see that it
[00:40:45] can actually
[00:40:46] truly help them with their lives and work
[00:40:48] you know they'll see it in a more
[00:40:49] positive light right because it's actually helping them Thank you
[00:40:53] We'll, we'll do a screen share
[00:40:54] TradBot, we forgot to mention
[00:40:56] sorry
[00:40:57] we forgot to mention that there's a
[00:40:58] marketplace so you can one-click import bot
[00:41:01] It's a very
[00:41:02] I'm not a work email triage finance app
[00:41:05] I'm a general, you know, school forms, bills, RSVPs, don't slip
[00:41:09] So, chat it out. Someone
[00:41:10] someone should try it. Yeah
[00:41:11] yeah. And, you know
[00:41:12] I'll just add on to that because I
[00:41:13] think that's a really good point
[00:41:14] And
[00:41:14] and that's how we think about building the product is like
[00:41:17] you know, AI
[00:41:18] I feel like
[00:41:19] a lot of people focus on these use
[00:41:21] cases that are like
[00:41:21] we're automating away this profession or this like
[00:41:24] thing. But when in reality
[00:41:26] AI can just like
[00:41:27] help you do boring stuff that nobody wants
[00:41:28] to do and allow you to elevate
[00:41:31] elevate your life and your experience to spend
[00:41:32] more time with people that you care about
[00:41:34] to spend more time doing creative
[00:41:36] fun stuff
[00:41:37] Nobody wants to do account
[00:41:39] you know, nobody wants to like be saving off receipts
[00:41:42] you know, and then individually categorizing
[00:41:43] ask an accountant, individually categorizing those receipts
[00:41:46] But a small business owner
[00:41:47] so X-ray
[00:41:47] you have probably an accounting team or you
[00:41:49] have like people to do this for you
[00:41:50] but it's like
[00:41:51] I can just have a bot do that
[00:41:52] For me, in my small business
[00:41:53] I can't pay somebody
[00:41:55] and that
[00:41:55] elevates the quality of my life so I
[00:41:57] can focus on my work
[00:41:57] right? Oh, I need to check my humans work
[00:42:00] because my humans make mistakes
[00:42:01] and then I'm like
[00:42:02] well, okay, you know
[00:42:03] now I need to run an
[00:42:04] agent alongside every other human
[00:42:06] Yeah, so, you know
[00:42:07] I think there's something to be said for like
[00:42:09] if you can create a delightful product that
[00:42:11] helps people just make their lives
[00:42:12] a little bit easier or spend more time with their family
[00:42:14] there's a lot to be said there
[00:42:16] I should also shout out Dr.
[00:42:17] Dr. Eggbot
[00:42:18] which is currently number one on the
[00:42:20] bot marketplace. I use Dr.
[00:42:22] Dr. Eggbot, number one, then Tinkabot, another great bot
[00:42:24] So Tinkabot wraps any API and turns it into a tool
[00:42:28] an MCP, a plugin actually, right?
[00:42:31] So you have Tinkabot
[00:42:31] basically anytime I want to create a custom plugin
[00:42:33] I say
[00:42:34] oh, Tinkabot, you know, check out
[00:42:35] typefully make me like a little plugin that
[00:42:37] I could use with my bots
[00:42:39] Lauren's bots, by the way
[00:42:41] I'm just a shill
[00:42:42] I just follow Lauren around and tell everybody
[00:42:44] how I use her stuff
[00:42:45] No
[00:42:46] you've got some great people that have featured
[00:42:47] bots. Shout out Lenny
[00:42:49] overheard, featured bot, Eric
[00:42:52] Yeah bot
[00:42:54] yeah it's interesting like that
[00:42:55] these bots are having more success than
[00:42:58] open AI like G P T
[00:42:59] s like remember back when they introduced custom
[00:43:01] G P T s
[00:43:02] and people were like kind of shipping those
[00:43:03] things
[00:43:05] yeah it's it's like really
[00:43:06] interesting to see this
[00:43:07] evolve over the years
[00:43:09] like it's probably like year three or four
[00:43:11] of this attempt at like
[00:43:12] building personal agents and now it's really
[00:43:15] starting to happen
[00:43:16] I really wonder how much is product
[00:43:18] versus how much is just
[00:43:19] waiting for the models to get good
[00:43:21] it's obviously hard to tell
[00:43:23] yeah I feel like it's a
[00:43:24] it's a mix of both I think I
[00:43:25] think it's definitely possible to have ideas that
[00:43:27] are true ahead of their time
[00:43:29] right like when the technology
[00:43:31] or even the
[00:43:32] the attitudes or you know how people want
[00:43:34] to use the thing is very different
[00:43:37] right and I think with Grok Bot I think
[00:43:38] we just had
[00:43:39] maybe great timing
[00:43:40] in terms of and also like
[00:43:42] a lot of the things we had been
[00:43:43] building had been
[00:43:46] I guess very complimentary cause I
[00:43:47] you know Cursor has been
[00:43:50] working on like cloud agents for a very
[00:43:51] long time so we spent
[00:43:53] a lot of time
[00:43:53] on that infrastructure and
[00:43:55] when we were building Grok Bot like a lot
[00:43:56] of the things that we built were
[00:43:59] things we could build upon right
[00:44:01] like with
[00:44:01] every bot having its own computer virtual machine
[00:44:05] you know
[00:44:05] versus having to only live in your computer
[00:44:08] because once the the bot has
[00:44:09] its own computer it actually starts to feel
[00:44:11] more
[00:44:12] like a colleague like a person with you
[00:44:14] know its own stuff
[00:44:16] so
[00:44:17] I think that
[00:44:18] yeah I I know I think the
[00:44:21] You know shout out to
[00:44:22] the people who came before us who tried
[00:44:24] different ideas you know I think
[00:44:26] yeah timing is timing is important
[00:44:29] I mean I think it's a hot space
[00:44:30] probably
[00:44:30] spicy question but you know there are a
[00:44:32] few other players
[00:44:33] anything to shout out things that are
[00:44:36] default there's you know instinct muse dots
[00:44:40] cloud duet everyone has a version
[00:44:43] anything you want to shout out anything you
[00:44:45] want to comment on the others also you know I mean
[00:44:48] I'll just say, like, those things you listed off
[00:44:50] they're not the same products
[00:44:51] And so if you look at what Grok Bot
[00:44:53] is and what it makes
[00:44:54] I mean, I still like, I'll, I'll be
[00:44:56] I'm factual. I'll tell you the truth
[00:44:58] It's like, Grok Bot has a computer
[00:45:00] right? And
[00:45:01] it is an agent that has access to a VM
[00:45:03] and so it can
[00:45:04] you know, has access to a terminal
[00:45:06] a browser
[00:45:07] all the same things you would have on
[00:45:08] a Linux VM. If you ask it to
[00:45:09] install software that is compatible with Linux
[00:45:12] it can do that
[00:45:13] right?
[00:45:14] And then it's also a part of the
[00:45:15] cursor ecosystem. So any
[00:45:16] plugin that's a cursor plugin is
[00:45:18] also a Grok Bot plugin. Not enough people know that
[00:45:22] You know, apps across every platform
[00:45:24] And not all of those products
[00:45:25] the reason I say this is because not
[00:45:26] all of those products do the same thing
[00:45:28] But Grok Bot does have this join meetings
[00:45:30] take proactive, be proactive in meetings
[00:45:33] be proactive outside of meetings
[00:45:34] integrate directly into Slack
[00:45:36] And so when you think about what a proactive
[00:45:39] always-on kind of AI teammate is that runs in the cloud
[00:45:41] I think this is the closest thing that
[00:45:43] we have today
[00:45:44] And we're shipping, I mean, every single week
[00:45:46] I make these videos
[00:45:47] Every day, every week I'm like
[00:45:48] how am I going to memorize all these
[00:45:49] features to talk about on camera?
[00:45:51] Like
[00:45:51] I don't know. So
[00:45:52] I'd say that's what sets it apart in
[00:45:53] my mind
[00:45:54] Said with very bold words
[00:45:58] No, I mean, it's, it's good to see the passion
[00:45:59] I, I would love, one behind the scenes
[00:46:02] and, and then we can
[00:46:03] we can sort of generalize out of Grok Bot
[00:46:05] because we've, we focused a lot on Grok Bot
[00:46:07] what, what's, what's something
[00:46:08] some kind of disagreements that you guys have internally?
[00:46:10] Like, you know
[00:46:11] take us behind the scenes of the design and
[00:46:14] products process
[00:46:16] So many, I think, well, we constantly have, so
[00:46:21] I think we have a lot of people
[00:46:22] who are very passionate about the product and the user
[00:46:24] user experience
[00:46:26] in large part because we dog food our
[00:46:27] own tools so much. Like
[00:46:29] we only basically work through Grok Bot
[00:46:32] And so people form these very strong opinions
[00:46:34] weekly held about their
[00:46:36] you know, their
[00:46:36] their preferences and how they like to work
[00:46:39] And I think we do often have very
[00:46:41] productive and healthy disagreements about how certain things
[00:46:43] should work
[00:46:45] you know, like a common one that we had early on
[00:46:48] actually, is this
[00:46:49] there was this constant tension between
[00:46:51] should we build a custom or bespoke UI
[00:46:54] in Grok Bot versus make it more agentic
[00:46:58] right? And we, we kind of feel like we've
[00:47:00] I think we've struck a good balance
[00:47:02] but even today, if you compare the number of
[00:47:04] like
[00:47:05] UI features that we have in Grok Bot's
[00:47:07] applications versus when we launch
[00:47:09] you actually find that there's not a whole lot of difference
[00:47:11] right? It's the same style UI
[00:47:14] you know
[00:47:14] we haven't overloaded it with a bunch of buttons and thing
[00:47:17] modals and dialogues that
[00:47:19] that pop up everywhere
[00:47:21] and so, you know, that's a constantly evolving
[00:47:26] I guess
[00:47:26] product vision. We're all
[00:47:28] always talking to each other about how we
[00:47:29] want to evolve the product
[00:47:31] But
[00:47:32] yeah you you do sometimes just get into
[00:47:34] again like healthy disagreements about
[00:47:36] where the product should go
[00:47:38] a lot of it just comes from a
[00:47:39] good place of you know wanting to build
[00:47:40] the best possible experience and
[00:47:42] sometimes as well we you know
[00:47:44] I think it's it's always
[00:47:45] important for us to remember the
[00:47:47] that tension again of
[00:47:50] yes you can build you know something bespoke
[00:47:52] for it versus just lean into the model
[00:47:54] capabilities and like have them
[00:47:57] do it for you And I'll just say
[00:47:59] one of the things I love the most
[00:48:00] about the team is just how
[00:48:02] receptive everyone is, and, you know, if you say something
[00:48:05] and it's like, if you say something that's true
[00:48:07] everybody listens to you. It's like
[00:48:09] very, you know, truth-seeking, meritocratic, like, everybody listens to users
[00:48:13] we're all on X
[00:48:14] we're all, like, responding to comments
[00:48:16] and then we just try and figure out
[00:48:17] what's best for our users
[00:48:18] Yeah, I, I, one way, you know
[00:48:20] I've been sort of building this thesis of an agent lab
[00:48:22] and effectively the Grok Bot and cursor team is
[00:48:24] an agent lab on top of the model lab
[00:48:26] which is the, the people training the models
[00:48:28] one way I've thought about it is actually
[00:48:30] everyone should have their own Grok Bot fork
[00:48:33] and that, and, right, like
[00:48:35] the only way to resolve disagreements is you
[00:48:38] you have, like, use my fork, use your fork, and like
[00:48:41] see, like
[00:48:42] have different branches and see if that works
[00:48:44] It might be too chaotic
[00:48:45] I don't know, but
[00:48:47] we have something kinda like that where we have
[00:48:49] we use a lot of feature flags
[00:48:50] so, you know
[00:48:52] often times I'll just go off and
[00:48:53] build something without telling anyone and put it behind a flag
[00:48:56] and then I'll say
[00:48:57] hey, try This experiment, you know, I'll opt you, I'll opt you all in
[00:49:01] tell me what you think
[00:49:02] and they'll tell me
[00:49:02] I love it or I hate it
[00:49:04] And I think that's part of our dogfooding culture as well
[00:49:07] where
[00:49:08] we actually do not ship features that do
[00:49:09] not get internal product market fit
[00:49:12] and that's why you see like
[00:49:14] you know
[00:49:15] even though we have like these
[00:49:16] insane number of like eleven thousand pull requests
[00:49:18] it's not like we're shipping eleven thousand features
[00:49:21] in fact, we're unshipping things all the time
[00:49:24] and that comes back to the original
[00:49:27] thing about having a actual product vision
[00:49:31] that's something that I think as of right now
[00:49:34] you still cannot replace
[00:49:35] right, with, with, with an agent
[00:49:37] We
[00:49:37] we have
[00:49:38] a good
[00:49:39] distribution of people who own different parts of our product
[00:49:42] like the product experience
[00:49:43] the design
[00:49:44] we have lots of great designers and PMs
[00:49:46] and the engineering side as well
[00:49:47] I think we all have A lot of flexibility and autonomy
[00:49:51] I would say the development of Grok is
[00:49:53] very bottoms up
[00:49:54] Like what I was saying
[00:49:54] right
[00:49:54] we have
[00:49:55] tons of feature flags where we're trying out different ideas
[00:49:57] and then ultimately what wins is product market fit
[00:50:01] not just anyone saying
[00:50:02] I want this feature
[00:50:03] right, it's, it's really about that internal product market fit
[00:50:06] Okay, broadening out from just
[00:50:08] you know, where you are currently
[00:50:10] how do you feel about just 2026 in general
[00:50:12] when you look back in AI
[00:50:13] you know, it's been a crazy
[00:50:15] crazy year, lots of stuff, outside of your, your
[00:50:18] your own both careers professionally doing super well
[00:50:21] what do you think about the landscape in general?
[00:50:25] I'll, I'll leave that open-ended for you
[00:50:27] whatever triggers. I have takes
[00:50:29] I mean, I don't know
[00:50:30] I'm just naturally like
[00:50:31] I found, I'm naturally an optimist
[00:50:33] and I like to see the best in people
[00:50:34] and that's just like part of my worldview
[00:50:37] And so, you know
[00:50:38] largely I've built my career on
[00:50:42] Trying to make fun things and share them
[00:50:44] with people
[00:50:45] And now I can do that like a
[00:50:46] hundred times as much as I used to
[00:50:48] do like one year ago
[00:50:49] And it's only accelerating
[00:50:51] And so then when I think about all
[00:50:53] the things I'll be able to do in
[00:50:54] the future and the things that I'll
[00:50:56] number one, not have to do
[00:50:58] ideally I'd never open my email
[00:51:00] right? Like ideally I'd never have to schedule
[00:51:02] a meeting on my calendar or do my
[00:51:04] expenses or do budgeting or any like adult
[00:51:06] stuff
[00:51:07] Like ideally the AI can do most of that
[00:51:09] right? And then I can spend my time like making videos
[00:51:11] going on hikes
[00:51:12] doing fun work with my colleagues
[00:51:13] Like to me that's incredibly exciting
[00:51:16] And to see products like Grok Bot that I
[00:51:18] never knew I needed
[00:51:19] right? And then it came along and now I'm like
[00:51:20] wow
[00:51:21] if I didn't have this thing for like
[00:51:22] a week I'd be cooked
[00:51:23] you know?
[00:51:24] It's funny how fast we adapt to stuff
[00:51:26] felt like you're giving like
[00:51:27] I couldn't live without this
[00:51:28] Even like coding agents are an example
[00:51:30] right? Like. Yeah
[00:51:31] We all used to do stuff before and now it's like
[00:51:34] I couldn't. Yeah, no, for real
[00:51:36] So, you know, I
[00:51:37] I won't yap too much about it
[00:51:38] I'll just say like
[00:51:40] You know, it's with Sean
[00:51:41] you mentioned some of the video stuff
[00:51:43] like I never had the time or resources
[00:51:46] and even if I was paying an editor
[00:51:48] it would just take so long to realize
[00:51:50] a vision
[00:51:50] But now it's like anything that I can think up
[00:51:53] I can have in a video
[00:51:55] That's insane like as as someone who likes
[00:51:57] to create stuff like for
[00:51:58] artists or creative that wants to lever these
[00:52:00] tools like that's that's really exciting so I'm
[00:52:02] very excited I'm
[00:52:03] very optimistic and I'm very
[00:52:06] I'm looking forward to
[00:52:07] to what's coming next I would also say
[00:52:08] it's increasingly harder to get human attention because
[00:52:10] the the baseline level of quality for everyone
[00:52:12] is going up like this
[00:52:15] there's some level of slop sloppness
[00:52:17] but then then you need like
[00:52:19] your your skills and your content creation skills
[00:52:21] are still
[00:52:21] very needed because
[00:52:23] you still have to rise above whatever else
[00:52:24] everyone else is producing and the the counterintuitive
[00:52:27] thing I would say is that some of
[00:52:28] my best performing content is
[00:52:30] the lowest fidelity
[00:52:32] it's just
[00:52:32] me walking down the street and then yeah
[00:52:34] I put edits on top of it but
[00:52:35] people always say
[00:52:36] oh you know like that doesn't feel overly
[00:52:37] produced yeah
[00:52:38] so there's a interesting how people change but
[00:52:40] like
[00:52:41] there's a lot more content a lot more
[00:52:42] people putting stuff out
[00:52:44] and people still have very low attention spans
[00:52:46] especially as they're flooded with more so
[00:52:49] yeah
[00:52:49] but I
[00:52:50] lauren what are you looking forward to
[00:52:52] or how are you feeling are you what
[00:52:53] are you not looking forward to I mean
[00:52:55] I think, I feel a lot of things
[00:52:57] I think 2026 has been very exciting for me personally
[00:53:01] of course
[00:53:02] you know, I, at the start of the year
[00:53:04] I felt very burnt out
[00:53:05] Now I feel so recharged and excited about
[00:53:07] the work that I do
[00:53:09] which is awesome, of course, for me
[00:53:11] I think there's also a part of me that worries about
[00:53:15] you know, like what I was saying earlier
[00:53:16] I think, you know, us being in this AI engineering space
[00:53:22] we are so
[00:53:23] we're really far ahead in terms of how the
[00:53:25] you know
[00:53:26] majority of people are thinking and using agents or chatbots
[00:53:29] right?
[00:53:30] And, you know
[00:53:31] I feel a lot of
[00:53:33] I guess responsibility you know in building
[00:53:36] Grok Bot and other products
[00:53:38] to
[00:53:39] really think about you know don't like have
[00:53:41] the
[00:53:41] empathy right don't don't forget about you know
[00:53:43] other people
[00:53:44] and that is something I want to continue
[00:53:46] doing
[00:53:47] because even with a lot of the content
[00:53:49] that I try to put out I try
[00:53:51] you know
[00:53:51] demystify things right
[00:53:53] like people are getting so caught up in
[00:53:55] AI is going to change everything it's going
[00:53:56] to you know like this
[00:53:57] magical new thing that will solve every every
[00:53:59] single problem and I think that
[00:54:02] I like to pair it with a bit
[00:54:02] more pragmatism and also kind of
[00:54:05] think about how to bring people along on
[00:54:06] that journey so they're not
[00:54:08] scared by this technology
[00:54:10] and instead they'll learn to see
[00:54:12] I hope they'll learn to see that
[00:54:13] you know it can be very positive it
[00:54:15] can actually help us
[00:54:17] as you know humans as as civilization
[00:54:20] you know actually
[00:54:21] do the things that we enjoy cause
[00:54:23] it it comes back to my personal story
[00:54:25] of
[00:54:26] you know like feeling burnt out
[00:54:27] and now that I'm having more fun
[00:54:29] you know I feel like I'm doing my
[00:54:31] best work
[00:54:31] and I want that for everyone I want
[00:54:33] everyone to feel like they can do
[00:54:35] their best work
[00:54:36] so
[00:54:36] That's an excellent way of saying it
[00:54:38] Yeah that's that's yeah that's like my personal
[00:54:40] goal for this year and
[00:54:41] next year is to continue
[00:54:43] doing that and sharing that message
[00:54:45] and if people are gonna be listening to
[00:54:46] you then you
[00:54:47] you should be trying out these things for
[00:54:49] yourself and
[00:54:50] developing an opinion and it's very hard to
[00:54:51] do that without really you know
[00:54:53] token maxing and
[00:54:54] trying out these things like I wouldn't have
[00:54:55] built all these opinions if I didn't
[00:54:57] do all that token maxing
[00:54:59] What's a sign currently that people have gone
[00:55:01] too far like
[00:55:02] You're like no like clearly
[00:55:04] you're you're wrong
[00:55:05] so for example
[00:55:06] some people draw the line at
[00:55:07] person L M personification person like
[00:55:11] right like if these are real people
[00:55:13] I care about the model welfare care about
[00:55:14] the feeling when you start talking about the
[00:55:16] machine consciousness and
[00:55:18] you dive deep that that's one version the
[00:55:20] other version is like
[00:55:22] okay you have spent a hundred billion tokens
[00:55:24] this week
[00:55:25] what did you ship yeah no answer
[00:55:27] right yeah
[00:55:29] yeah I certainly think that
[00:55:31] the I mean the two the
[00:55:32] the consciousness one I I don't know I
[00:55:34] think like I feel like I I
[00:55:38] I don't wanna like
[00:55:40] confidently say one way or another whether
[00:55:42] because I think that
[00:55:44] who knows
[00:55:44] right like I I don't know like
[00:55:46] how how it will evolve so I don't
[00:55:47] wanna I wanna reserve my opinion
[00:55:49] for later
[00:55:50] then on the second piece I think that
[00:55:52] the with the Token usage thing
[00:55:54] Yeah
[00:55:54] I do agree. I think that people can
[00:55:56] get into what I call like productivity theater where
[00:56:00] you know, you're working on my
[00:56:01] I'm working in my factory setup
[00:56:03] you know, it's going to be so cool
[00:56:05] When I do this thing
[00:56:05] it kicks off that thing and I'm like
[00:56:07] really?
[00:56:08] But yeah, like, and then the questions come like
[00:56:10] well, okay, where are the tokens actually going?
[00:56:12] Well, I built the factory
[00:56:13] It's so nice. I built the factory
[00:56:15] but I have no
[00:56:15] the factory produces nothing. The productivity trap
[00:56:18] right?
[00:56:19] I have a notion
[00:56:20] heptabase and all these and like
[00:56:22] you're, you're managing your processes
[00:56:23] Just use Apple Notes
[00:56:24] bro. But you're not doing anything like
[00:56:25] well, what did you get done?
[00:56:26] You made a great system in a week
[00:56:27] Yeah
[00:56:28] I mean
[00:56:28] this ties very closely to the idea of Grok Bot
[00:56:30] It's like, you know, in a way it's simple
[00:56:32] it's like very chat forward and
[00:56:34] that might be in the middle of that
[00:56:36] of that bell curve perhaps
[00:56:38] What was your goal? Did you get the
[00:56:40] thing done that you intended to do?
[00:56:41] If your goal was to ship something
[00:56:43] and you're not shipping something
[00:56:44] and you're spending all your time configuring your setup
[00:56:46] well then, that is a poor use of money
[00:56:49] which is what tokens are
[00:56:50] I think that's a form of the bell curve
[00:56:52] right? Like you full send
[00:56:53] and then you come back
[00:56:54] right? And that's like
[00:56:55] you go through it
[00:56:56] and you're like, no, no, no, but you know, the Apple Notes is fine
[00:56:59] right? I'll be the first one to tell
[00:57:00] you I've wasted time and money
[00:57:02] on all of these things
[00:57:03] I've wasted, yeah. I'm wasting time and money
[00:57:06] But like, like, because you have wasted
[00:57:08] then you're, then you have some basis of like
[00:57:10] actually, there was this part
[00:57:12] which turned out to not be a waste
[00:57:13] man
[00:57:14] Yeah. And like, well, no one else is paying
[00:57:16] Yeah, you could call that learning
[00:57:17] I guess
[00:57:18] That's what we call learning
[00:57:19] Yeah, it's like lessons learned
[00:57:21] because even if the
[00:57:22] you may not actually end up using that
[00:57:24] as part of your workflow
[00:57:25] maybe you'll be inspired two months later
[00:57:27] right, based on that experience
[00:57:28] and so
[00:57:29] I think, because like, one of the dangers of my
[00:57:32] what I do
[00:57:33] is that we are a hype machine
[00:57:35] It feels a bit irresponsible
[00:57:36] I mean, you could also look at it like
[00:57:38] Even pre-AI, there was plenty of
[00:57:40] there were plenty of things I built
[00:57:41] that I then deleted and rebuilt
[00:57:43] and that wasn't a waste of my time
[00:57:45] I like learned what the right way to
[00:57:46] do these things were. There are plenty of
[00:57:47] things with AI that I've built that I
[00:57:49] do not use and that
[00:57:50] I have rebuilt or adapted
[00:57:52] same thing with productivity tools
[00:57:53] And so I think through that lens
[00:57:54] if you learn
[00:57:55] I think that might be the differentiator
[00:57:57] If you learn from it and change the
[00:57:58] way that you're behaving
[00:57:59] based on the inputs to the system to get different outputs
[00:58:03] that is a learning experience
[00:58:04] right?
[00:58:05] Yeah
[00:58:05] Well, I think it's like the same
[00:58:07] parallel with like when you do like code rewrites
[00:58:10] you know, often people say like
[00:58:11] oh, I went from like
[00:58:12] I don't know, PHP to Rust or something
[00:58:15] and then they'll, they'll like laud like
[00:58:16] oh, you know, because of Rust, we were able to do
[00:58:19] it's so much faster. But in actuality
[00:58:21] it wasn't just a one-to-one port
[00:58:23] You also
[00:58:24] use the learnings that you had building the
[00:58:26] first thing to build the second thing slightly differently
[00:58:28] And so, you know, there, there
[00:58:30] it's not like the first thing had no
[00:58:32] value
[00:58:32] or the second thing is superior in every
[00:58:34] way. It's like. If you just built it first in Rust
[00:58:36] trust me, it would have been much worse
[00:58:38] Yeah if you wrote it by hand in
[00:58:39] rust maybe it'd be worse you
[00:58:41] shoot yourself in the foot but it's fun
[00:58:42] now too right people are like oh
[00:58:44] build this do it in rust just
[00:58:46] just do it in rust cause I think
[00:58:47] it'll be faster
[00:58:48] for the plot for the plot
[00:58:51] I I do think like you know
[00:58:52] there's this whole question of
[00:58:53] will something replace github
[00:58:55] I think like the
[00:58:57] the the choice of language does matter less
[00:58:59] these days
[00:59:00] obviously it does take a lot of tokens
[00:59:01] to convert things from prompts to executables
[00:59:05] but yeah
[00:59:06] that's
[00:59:06] something I do think it's not the same
[00:59:07] as
[00:59:08] months of this does beg the question I
[00:59:10] was gonna end here but like I have
[00:59:11] to ask
[00:59:12] if you were to rewrite Grok Bot
[00:59:14] with all your learning
[00:59:16] what would you do differently
[00:59:19] how would we rewrite it
[00:59:21] I don't know I think
[00:59:22] I think we
[00:59:23] well
[00:59:24] the
[00:59:24] honest answer is not a cop out it's
[00:59:26] like we are rewriting it on a constant
[00:59:28] basis like we are
[00:59:29] constantly reinventing Grok Bot in terms of
[00:59:32] How we think and evolve the product
[00:59:34] yeah
[00:59:34] I think we constantly think about
[00:59:36] how do we build the best possible experience?
[00:59:38] How do we be
[00:59:39] you know, better lessened or AGI pilled
[00:59:41] right? And not build stuff that's gonna be
[00:59:43] obsolete in six months
[00:59:45] So I think from that lens
[00:59:47] you kinda have to always be reinventing
[00:59:49] it constantly or you're gonna be
[00:59:51] building the thing that you'll be
[00:59:54] you'll be building the tool for six months
[00:59:55] ago rather than six months ahead
[00:59:57] And then if you're
[00:59:58] you know
[00:59:58] then that's doing a disservice to our users and customers
[01:00:01] right? So I think it's
[01:00:03] it's the, the
[01:00:04] the nature of the job where we kinda
[01:00:06] have to constantly reinvent and think how will
[01:00:09] how will it all change
[01:00:10] I would say at some level you have to
[01:00:12] right? Part of
[01:00:13] good harness engineering is it's kind of
[01:00:15] limitations for where the model is today
[01:00:18] and as we've seen as models get better
[01:00:20] you can, you know
[01:00:21] strip back some of the guardrails or at
[01:00:23] least change them
[01:00:24] Yeah, awesome. I think, sorry, go ahead
[01:00:26] Oh, I was going to wrap it up
[01:00:27] but unless you have. I was just going to say
[01:00:29] less on the building side
[01:00:30] one thing I'm
[01:00:31] constantly asking myself is how we can talk
[01:00:33] about products like these such that they resonate with people
[01:00:36] and even people who have never used AI before
[01:00:38] And so, you know, much of product development
[01:00:40] increasingly an amount of product development is
[01:00:43] distribution and telling a story
[01:00:45] And so, it's like
[01:00:47] what is the story that we're telling?
[01:00:48] And in some ways
[01:00:49] that might be more important because that then
[01:00:51] shapes what the product does
[01:00:53] Yeah, because like, you can't make anything a reality
[01:00:55] so you might
[01:00:56] as well get the story right
[01:00:58] Yeah. Yeah. Before we wrap
[01:00:59] you know, closing question is basically
[01:01:01] it's your first time on Layton Space
[01:01:03] How do people help you outside of Trek
[01:01:05] Grok Bot, anything you have for the audience?
[01:01:10] well I think using using Grok Bot is a
[01:01:13] great way and and I think
[01:01:14] you know we we love
[01:01:15] hearing feedback from our users
[01:01:18] you can actually send us
[01:01:19] I actually don't have a lot of people
[01:01:20] know this but you can actually tell your
[01:01:21] bot to send us feedback
[01:01:23] so that's actually like hidden yeah you put
[01:01:25] it on you put it on X and
[01:01:26] there'll be
[01:01:28] thousands of people that'll I'm not send I'd
[01:01:29] send feedback to directly to the engineers
[01:01:32] and then when you do that then yeah
[01:01:33] it'll send us literally like a message that
[01:01:35] goes into our Slack channel and then we
[01:01:37] have some bots that will pick it up
[01:01:38] and actually like work on those things
[01:01:41] so
[01:01:42] yeah definitely keep keep the feedback coming you
[01:01:44] know
[01:01:45] we hear you on all of the feedback
[01:01:47] that you have and
[01:01:49] I guess the best way the best way
[01:01:51] to support us is
[01:01:52] you know by using Grok Bot and
[01:01:53] tagging bot on X
[01:01:55] and you know giving us your feedback and
[01:01:57] being honest with it too like tell us
[01:01:58] where it's not great and we'll we'll work
[01:02:00] hard to improve it
[01:02:01] Be honest use the product we want to
[01:02:02] hear you
[01:02:03] we listen to you I'm on X Lauren's
[01:02:05] I might be on X a little too
[01:02:06] much but if you respond to my stuff
[01:02:08] I read it. Well thank you so much
[01:02:10] congrats on the incredible year you guys have
[01:02:11] had
[01:02:12] you're also great storytellers
[01:02:14] and
[01:02:15] it's it's amazing to see the talent density
[01:02:16] that's come up
[01:02:18] it's it's just
[01:02:19] enormous like the the deep bench that
[01:02:21] cursor now SpaceX
[01:02:23] as I has right like
[01:02:24] it must be so great to
[01:02:25] work with awesome coworkers
[01:02:27] hopefully people listening can also
[01:02:28] apply and like try to
[01:02:30] join you as well
[01:02:31] Yep. Also congrats Grok Bot 1.0 launch
[01:02:34] 1.0. Yeah. 1.0. Give it a shot everyone
[01:02:37] Awesome. Thank you. Thanks everyone