# Grok Bot Q&A with Lauren Tan transcript | Matt Palmer

- **YouTube**: https://www.youtube.com/watch?v=doLKqG8TefU
- **Transcript Source**: https://viewrankai.com/tools/youtube-transcript/doLKqG8TefU

- Glossary-proofread: normalized ASR product/project terms (`Grok Bot`, `pstack`, `gstack`, `Dr. Eggbot`, `SOUL.md`)

---

This is the full transcript of Grok Bot Q&A with Lauren Tan, published on YouTube by Matt Palmer. Every paragraph carries the moment it was spoken, so you can click any line to jump straight to that point in the video, search the whole thing for a word, or copy it out.

0:00Hello, hello, everybody. We're, we're live. Hi. Thanks for joining us on Friday the 13th. It's, you know, Lauren and I were talking, we figured, it was, it's already an ominous day, I feel like, with the, the FAA, the ground stop, you know, it's like super rainy outside, Friday the 13th, we might as well, might as well do a little bit of a live stream, so.

0:21Flying, flying home tomorrow as well, so hopefully my flights are all good. yeah, so thanks so much for spending your Friday night with us. We're gonna, take a look at the, at the chat here, we're just gonna start answering some questions, hanging out. if you've been following along this week, we announced, Grok Bot 1.0, so big release. I guess maybe to kick it off, Lauren,

0:41what's your favorite feature in Grok Bot 1.0? Oh, so many. I think definitely the, well, I like the shopping features a lot, for sure, since I do a lot of shopping. Okay. Gotta buy some, buy some clothes, buy some Crocs. the meetings feature is also really nice. I don't know if, if you all saw, but,

1:00Grok Bot can now join meetings on your behalf. So, Google Meet, Zoom, it can take, you know, meeting notes, it can, it can even actually, I, I don't know if people know this, but you can act, the, the bot can actually respond in the meeting chat. So, if you say like, hey, Lauren's bot, like, you know, like, do something, it'll actually go off and do the thing and

1:20respond in the chat, which I think is very cool. Yes, I think most people, when they hear like meeting bots, I've been talking about this, it's like, oh, like, those things, those annoying things that join your meeting all the time, but this is not that. Like, this is a bot that is in your meeting, but then it's in the chat, you can be like,

1:35any connector that's connected to Grok Bot. Your bot can do in the meeting, right? So you can be like, oh, go look through Notion for me, go look through Slack and do this thing. Which I think is like kind of what I've always wanted in a meeting. It's like you have a personal assistant that's like answering your questions in a

1:48meeting, which is pretty cool. so we can run through, sort of run through some of these questions here. Actually, this is interesting. Can you tell us your MacBook Pro specs? We need to know, Lord, what are you, what are you running over here?

2:01Got a 16-inch. I, I have a 16-inch 2024 M4 Max with 64 gigabytes of RAM. 64 gigs, let's go. so mine's a little bit newer. so I got a M5 Pro, also 64 gigs. And I have a 14-inch, but I started later than you. I started, I started a couple months ago, so I lucked out.

2:24okay, let's see what else we got here. You got any, any questions? Maddie, why is Lauren's laptop so much bigger? She's mogging the heck out of me right now, isn't she?

2:38Grokbot and CarPlay, that's a cool one. I, I kind of like that. We have Grok Bot and Teslas already. CarPlay would be, would be a neat follow-up, I think. I love Grok Bot and Tesla. It's really fun just getting your updates while you're driving. When can we get Grok Bot merch? Grok Bot merch on the way. We're actually working on a team is cooking. so,

2:55actually the, the SpaceX team is just really outstanding. We have a really amazing merch and events team, so they, they support us with some of the merch. so Grok Bot merch on the way. Shout out to our designers, who our designers are super awesome. iOS widgets and Apple Watch, those are interesting. I like both of those. but we're really here for Q&A, so if you have questions, I, we appreciate, we appreciate the, the feedback,

3:19but we're also down for questions. Any plans for Apple Health? I actually like this one since we've been doing like a lot of iPhone services. Yeah, I Actually, so don't, don't quote me on this one. I, I think we are working on it. I'll have to double check, but, yeah, it's, it's, we, we, we get this question a lot, and I think we, we have some,

3:37someone's working on Apple Health support. Should do a stream with Benji. Yes, shout out Benji. You're the man. Benji doesn't like, he told me he doesn't like cameras. So if we all can convince Benji, just go tell Benji to get on the stream with Potato and I, and we'll get him out there. actually, I see, I think I see the, the mic.

3:54We had a tool called to check remaining usage. we actually do. so if you look at the usage tab in, so if you go to your Grok Bot and click on your picture and go to settings and go to, usage and billing, under the Grok Bot usage, section, it now tells you, you can filter by bot.

4:17so you can get a really good breakdown of where your token usage is going. and my best tip is if, if you have a lot of routines, try to like consolidate them or remove them or just make them less, run less because routines can use up quite a lot of usage. so that's a pro tip for you.

4:37Another pro tip, underrated are webhooks. So, right, we can think about routines as running on a given time, so every like hour, every couple hours. Webhooks are actually kind of like you're triggering your bot to take action from an external service. So, you know, what's a good example? You know, you could say like, if this thing happens,

4:55then trigger my Grok bot and most services support webhooks. So like if you were connecting linear, for, for example, I think linear has a native webhook, integration. So you could use that webhook to trigger a bot and then bot doesn't wake up every single time it needs to, only when you take the action.

5:10Yeah, webhooks are really good. It, it is a little bit hard to find. I, I definitely recommend just asking your bot to help you. you know, like maybe some of your routines can actually move to webhooks. And then another thing that we're trying to, to look at is there's a new MCP events spec, which is going to be really cool as well, because it lets the, so for, you know, not, those of you who don't know what I, I just meant, I said, so like right now with routines, you know, bots have to, like maybe wake up every hour or what, however often you set up the schedule and then like check the thing for you,

5:45which can be quite wasteful cuz you know, maybe you check, I don't know, your calendar and nothing changed, but that still uses token usage. So supporting something like events, you know, means that the bot only wakes up when an actual thing happens. So, you know, that will be quite useful as well. That would be big, yeah. Oh, this is a good one.

6:05Matt and Lauren, what are your thoughts on sharing bots across different accounts? I want to invite my friend to try my bot. You can create templates inside Rockbox. So a great way to do this is you go to the, you know, the settings on the right, you click the share icon, you can turn your bot into a template, and then you basically you're creating like a public copy for your friend that

6:22doesn't contain any private information. You send them that link. Lauren and the bot team have made it super easy to install templates, so one click and it's installed. So, yeah. Yeah, I love bot templates. They're like one of my favorite features cuz, you know, it's very easy to do and you know, people have a lot of interesting ideas and like best practices and you can just,

6:44build on their shoulders essentially. Like I, I have a few bots of my own, you know, that I've made like Dr. Eggbot, Tinkerbot, and I've made them available as bot templates. so yeah, I do love bot templates a lot. I'll be the first one to tell you that yes, absolutely, you're standing on the shoulders of giants because I just use all of the orange stuff and it makes my life so much better. So,

7:06when will Grok Bot be able to do my dishes? unfortunately that is, that is not on the, on the roadmap as far as I know.

7:15Let's not say never. Never, never say never. I could see, you know, Optimus robot integration 20, 2027. Maybe Grok Bot could, yeah, like, I mean, you could always have Grok Bot send your, I don't know, your sibling at home or, or your spouse or someone. Your, your spouse will not be your, will not be your spouse for,

7:34very long. maybe the dishwasher has Wi-Fi. Good catch. is there an easy in-app to give your bot an email and phone capability? Abs, oh, I'm so glad, I'm so glad you asked. Yes, so you can, basically do both of those things. If you ask your bot for an email address, your bot will get you an email address.

7:53It's at mail dot Grok Bot dot com. And just a week or two ago, we launched calling. Yeah. yeah, so your bot can make phone calls on your behalf. Really great. Yeah, I've, I've, I've sent my, my spouse a few phone calls already using it, but it's great for, you know, like, you know, sometimes you need to, like, make a call to your dentist or someone, while you're busy with a meeting, and it's quite nice to just be able to tell your

8:20bot, like, hey, I need to reschedule this thing, can you just do it for me? Yeah, or another really good one is waiting in line. Like, cause on the phone calls it'll hand, the phone calls can hand the bot's call off to your personal phone number, so the bot can, like, call the DMV or something and wait in line or call your

8:35insurance company, and it can also navigate phone prompts. The fun thing is that you can actually see the live transcript, so if you're, like, doing work, you could have bot open, like, on the side and be like, okay, like, I'm following along with this conversation, now I'm going to take over, I'm going to jump in. oh, someone says they scheduled a dentist appointment this week with it,

8:51that's sick. I'd love to see that.

8:57Damn, I wish I had Dr. Eggbot to check the mic. I need to look into that. Let me try to see if I can answer any more questions.

9:07Anyone working on the Slack integration? Yeah, we are working on the Slack integration, and it's one of my favorite features of Grok Bot. you can, you can add your bots to Slack. and, and then you can talk to your bot there, and you and your, colleagues or teammates can talk to your bots as well, which is really nice.

9:31how many bots? I, I don't know about Matt, but I have, I wanna say, 12-ish bots. I don't think you need that many bots, to be honest. I think you can get a lot done with just a single main bot. but anyway, Matt's back. Is Matt working now? Any bot setups for whole family use?

9:58Oh, that's a really good question. I think. We've definitely heard that request, yeah, I think bots for family use is definitely like quite a common request. I think we have some, we've discussed it a little bit about like what that could look like, but I don't know if we have anything concrete yet. But, yeah, definitely have heard the, this,

10:20acknowledge this request. I think one that I hear the most often is like, I want to share a bot with my spouse or I have children, I want to be able to, you know, do some stuff with my family. I've actually seen a ton of really cool family use cases for bot, both on the, like, we just announced a tail scale

10:37integration, which is really cool. And that integration lets you basically host servers, MCP servers on your tail net. So say you have a home network, you have a Mac mini running, you can run MCP servers on that tail net. Connect to them directly through bot. And so I was talking with some folks, and one gentleman said he uses it every night so that when he's coming home from work, he can build playlists for his kids to listen to before bed using his Plex

11:02media server on his tail net, which is pretty cool. Separate, but also home networking. I was chatting with someone, actually the guy, his handle's at Matty. I'm jealous because I'm at Matty P. And he told me he uses his bot to run network diagnostics. He was trying to play PS5, I guess, with his son.

11:22And the network wasn't working. And so he just fired up his bot and he was like, help me fix it. It helped him like decongest his Wi-Fi and increases his ping speed. Pretty cool.

11:34We have gotten some questions about the usage limits. I think what I will say is we definitely are aware of that. I think, you know, we shared a tip earlier about like how you can make your setup more efficient. Definitely recommend going into your settings, and then looking at the usage tab, and then looking at, the Grok Bot usage section, and then go by bot,

12:00and then you can very quickly see, like, which bots are using most of your usage. and then if you install something like Dr. Eggbot or, you know, talk to one of your bots, you can actually tell it to help you reduce the cost of that bot. so definitely, you know, we actually, Sam Sekolin, one of our colleagues, actually wrote a post today about, some improvements we made to the harness, and, GrokBots are quite a bit more efficient now, so

12:28your usage should go a little bit, a little bit further. But, yeah, definitely recommend, you know, looking at the usage tab, look for, you know, routines that you don't really use anymore, and, delete them all, right? And, That's what made to get your usage under control. When, when did those harness improvements go live?

12:49I believe, I have to check, but I think either today or yesterday. Okay, cool. That'll be cool cuz, you know, I know folks have been asking, me quite a lot. Yeah. Oh, no, it was today, nine hours ago. Nine hours ago. Okay. Sam said, maybe, we can, can you share this on your I, I don't have screen sharing set up for this,

13:07so I don't want to. I'll just dump it in the chat. Yeah, dump it in the chat. Nice. Oh, you may not be able to send links. I do have some auto mod stuff going on. Stop, you're going to get banned. There's probably a reason the chat has been so nice and that's why cuz I have

13:20crazy auto mods. I can just read, I can just read it. So Sam Sekolin, one of our teammates said, we shipped a few Grok Bot harness optimizations this week. You should get 7% more usage out of your plan and up to 15% more on routine runs. So that's a really nice improvement. Shout out to Sam and our rest of our teammates working on the harness

13:45for those improvements. That's six, seven percent out of the plan, 15 percent on the routines. That's great. Yeah, so, you know, the other thing, I'll echo what Lauren said, the two biggest things that I see from people when they're saying, oh, like my usage is low, is they have a lot of routines running. And so I'll chat with people and they'll be like,

14:02my usage is low, but I have six bots running 15 or 20 routines. And it's not just the number of routines, but if those routines are very heavy, you know, like your bot runs every, maybe it's once a day, but then does like a ton of stuff, that's like the equivalent of you chatting with bot for like 15,

14:1820, 30 minutes, you know? So really take those routines into consideration. And then also, obviously, like how much work each routine is doing, and that's where those like webhooks could come in for like the routine side. Maybe they get triggered less often. And then thinking about the things that we're putting in context, right? Anytime you give something to AI, You're putting that,

14:37that information into context. So if you're uploading like giant documents, Lauren, maybe there's some, some harness work that's being done around this, but those large documents can go into context if you're giving an agent like a massive CSV or something like that. Cool. Another question that is, that someone asked is like, you mentioned it can now get an email and do calling text as well. It can actually.

15:04We, I think this was yesterday or two days, I'm sorry, my. Yeah, it was like, it was like earlier this week. It was actually one. Yeah, yeah. We, we released support for Apple messages, iMessage. So you can connect your Grok bot to your messages and you can text people, you can read some texts as well.

15:22so that's like a new feature that we just added. This is a good one. One password integration for business accounts. Apparently we only support personal or family. So that's a good feature call out. I'll take that note down for the team. and then another one I saw on here, I'm implementing this throughout our company and I'm looking how best have bots communicate between other team members'

15:40bots. Maybe we could talk, we do this internally. so you can think about a bot as kind of like an internal tool in many ways. Like this is how I like to explain it. And you can create a team bot, like when you have a bot that's really powerful workflow, you can create a team bot and share it with your team if you're on a

15:54Teams or enterprise account. And then you can access that team bot either in Grok bot or in Slack or Microsoft Teams. and so one great way to have bots communicate between other team members' bots is to either add the team bots, you know, use them yourself, add them to your, your account, and then you can have them talk to each other. Or in Slack, you could be like, hey, you know, like at copy review bot, like, you know, look at my marketing copy and then pass it

16:19off to like my launch bot, you know. And you can mention multiple bots in Slack. You do that, right? I do that a lot, yeah. Yeah, I was mentioning earlier that I think bots in Slack are one of my favorite features because, you know, I think it really makes your bot feel more like a teammate,

16:36right? It's, it's, it's in there with you on Slack. I mean, now we can join meetings as well. but, you know, like we do a lot of our collaboration and communication over Slack. So it always, it always feels very natural, right? Like, you know, someone gets a cool, a really cool idea for a feature or they spot a bug, right? And, and then just someone just goes in there, creates us a, a new Slack thread and just says like,

16:59hey, at potato or at whatever their bot is. And like, can you fix it? or can you build this thing? And then Because it's just happening in Slack, we can, we can collaborate on it, you know, we can like, we can, we can chat, we can share the, the conversation together. So it feels very much like you're collaborating with a teammate,

17:16right? Your bot is, is actually a teammate. so yeah, definitely one of my favorite features for sure. Well, yeah, a lot of stuff I'm seeing here. Support for server-side inference hooks. You can kind of get access to local inference. I just mentioned this tail, tailscale plugin. So if you have like a, you know, if you're running like a Mac mini at home and you want to run local inference on that and then expose it as an MCP server,

17:39Grokbot could theoretically then call that. There's some workarounds, so you can kind of do it right now, but we hear you. I get a lot, I get that question a lot.

17:49I see, I, I actually see a lot of questions about like long-term context drift. Do you want, do you have any, like how do you, how do you think about that? I see. Yeah, I, I can definitely say the, the team is very aware of this. We are working on we're definitely working on a few solutions there. So one tip I have is that, you know, particularly for routines or things that you want your bots to do consistently and regularly,

18:14you can actually tell your bot to create a skill for you. and then, you can also have the skill stored somewhere. So, for example, you can put it on origin, which is our Git forge, you can put it on GitHub, and that lets you version control the skill, you know, so that, even over very long conversations, and routines, the Behavior will always be consistent because the, the bot's always going to follow that same skill cuz it's,

18:43you've basically moved that out of the context window into its own truth. So that's one solution. but we are working on like, you know, things around like memory and like improving that system so that, you know, once your agent remembers a fact like you've mentioned, it will never forget, right? And it will in fact use it, you know, for example, if you say, my favorite coffee order is like a flat white,

19:09right? And it should, it should remember that. Are you a flat white girl? you know, funnily enough, I don't drink coffee. Cause I was going to ask you what the difference between a flat white and a cappuccino was, but, we can save that, that question. I do know this because I was chatting with a barista the other day,

19:25but maybe this might be a story. So a flat white, they call it a flat white because the foam is flat, there's less air in the, and chat can correct me here, if I'm just totally, totally full of it, but I do want to actually there's some, a couple of good Questions in here. So Stormy says, how does

19:41Lauren have 12 bots and I have 16? I imagine you would be running dozens or hundreds of bots. I think my take on this is Well, I definitely went through like a midwit bot curve, where I was like, okay, I had no bots, and then, you know, we Grok Bot came out, and then I had like

19:58100 bots. That's an exaggeration. I had too many bots to actually keep track of them all, and then I think the like zen version of this is I tried to think about bots like tools, and I tried to create a bot for the problems that I'm trying to solve, and if I have a problem that is I'm consistently solving,

20:16that bot sort of becomes a tool in my tool belt. Otherwise, there are other bots that are sort of ephemeral tools. For example, like on my personal bots, I'm like, oh, I'm selling this thing on Swappa, like I'm selling it on like a marketplace for selling Apple devices or marketplace or whatever. I'm going to create a bot for that task.

20:33Sometimes I'll use Dr. Eggbot to do that. I don't actually sell that much stuff, so it's like one off. On the flip side, I always write a lot of copy. I always need help with my writing, so I have a specific bot for doing that. I don't know. How do you think about it? Yeah, I think I had the same,

20:47the same journey that you did. You know, when, when we first were starting to work on Grok Bot, you know, I thought, yeah, maybe I'm just going to create a team of 50 bots, right? Like, and paralyze myself. But then I started to realize, oh, oh, oh, actually, this is quite a lot of work to manage all of these bots.

21:01So I've consolidated a lot of them. And I think my mental model for a bot is, you know, like kind of what I was saying earlier. I think of them like an actual teammate. So I give them all like names, like as if they were people, like a virtual person, you know, and, and then I have like, like I have a bot that just manages my, my X account for me,

21:19and like goes through my mentions and whatnot. I have a, a bot that does all my engineering work. I have a personal assistant bot. and so the really cool thing about bot, I think, is that, for a lot of, cause I do a lot of coding work, a lot of the, the, that coding work goes into something like cursor projects or

21:39cursor cloud agents. So those are like, you know, what kind of like what you were saying, they're more ephemeral, they're throw away, they don't, they don't really deserve a spot in my sidebar, right? Because they're not a teammate, they're just more like, it's just more of a collection of work. And yes, maybe the project may go on for a week or two weeks, but at some point, you know, it's, it goes away, like the project is completed. So, I was saying this earlier as well, that I,

22:06I don't think you need to, you know, have create a ton of bots. You can get a lot done even with one or a few bots. Yep. And that's a, that's a question here. Should we, should we use a chief of staff? This is why we have the, primary bot. So if you haven't seen in Grok bot,

22:20you can assign a primary bot now. It has like a little star next to it. And that's kind of like our idea of like a chief of staff. You can call it Grok bot, you can call it chief of staff. and you can think about that bot like a chief of staff. So I just kind of want to throw that out there. and then also I see a couple of questions around like,

22:37hey, you know, do you have an integration for X, Y, Z? A really great pattern is you can just, anything that has an MCP server, an API, you can turn into a custom tool for a bot, a custom plugin, and Lauren has a great template called TinkerBot that you can use to do that. So, really anything, you know, that, that has an API, like someone said, collab with DoorDash, like there's a early access DoorDash, like MCP, you can plug that into Grok Bot,

23:02and you can use that out of the box. good question here as well about explaining the difference between Cursor Cloud Agents and Grok Bot.

23:13yeah, my mental model is, again, you know, like Cursor Cloud Agents are they're kinda like bots, in the sense that they have their own computer, you know, they have their own machine, it's not your, using your machine. And I, I think of them more as, like a little helper for your bot, that does a task, and then it just goes away. it's, it's one way to actually help your bot multitask as well, particularly for engineering work, because when, if you tell your bot to do the coding, then it's, it may, essentially it's kind of like blocking, I guess,

23:48because it, it's focused on one task. but if you spawn cloud agents, then those cloud agents can take the responsibility of doing those code changes for you. and yeah, it's, it's a really nice way to, organize the work, in my opinion. agreed. And I think this is actually one of the most powerful ways to use Grok Bot,

24:10and it's, it's, I don't think people know about it enough. Because you can think about a, a cursor agent, it's a very, specialized harness, like it's a coding harness. It's a tool, it's like a professional tool for writing code. But what a lot of people, a lot of engineers and others have realized is that

24:24coding harnesses are just very good for doing, like, complex work. so like Lauren, Lauren mentioned, you can use Grok Bot as like an orchestrator, where Grok Bot is like kicking off these, agents in the cloud, and you get to, a couple things out of this. One, like she said, there's separation of context. So that coding agent can kind of, you can put a bunch of skills, you can put a bunch of, like, connectors and workflows in that coding agent,

24:48that Grok Bot doesn't have to worry about and keep in context. But then two, you can start to do more complex tasks, or use different mixes of models, or even use, like, cursor routing to do some kind of cool Stuff. And this ties back to like someone asked in the chat like, hey Matt, do you edit video?

25:03Can you edit video with Grok Bot? Yes, 100% you can edit video with Grok Bot. Once you start trying to do like really, really complicated video operations, it actually really helps to having a coding agent harness. And so my video editing workflow is often Grok Bot to cursor cloud agents and then a bunch of custom stuff on the backend for

25:23how I like to do it. And projects are really cool as well because you can actually have like one shared, like basically a cloud project is like this almost unlimited context window shared chat. And so Grok Bot can chat with this like project where you build up all this context. It's an interesting, an interesting pattern. Yeah, I think we do actually get this question sometimes of like what's the difference between Projects and bots, that's another thing that we've been, you know,

25:54trying to figure out on the team how to make that clear. but, you know, again, I, I, again, I find like the analogy of, you know, my bots like kind of like a virtual person or a teammate. And, you know, like, like Matt, for example, I'm not saying you're my bot, but imagine if, imagine if your teammate was a bot.

26:14Your teammate works on multiple projects. So, that kind of maps quite, quite well for me. So, like, you know, you have a project to, like, make your live stream set up. You have a project to, you know, work on a doc. Yeah, and I'm getting distracted because I just looked at the video and I am

26:30absolutely getting laptop mogged by you right now. Like, it's just so obvious. I'm so self-conscious of it right now. Like, maybe if I do this.

26:40That was it. It looks less egregious now. Oh my gosh. Can you run? Oh, I like this. Can you run through the best coding workflow now that we have Grok? So, one thing that I've really, so, okay. Here's, I'm going to give you my, my grand theory. I've been thinking about this. What I've been noticing on X specifically is I've been seeing a lot of very high taste software engineers, people I would say I respect in,

27:07in software engineering, and they're using Grok Bot. And to me, that's like, wow, these people like care about products because like, a lot of software engineers are just like, okay, if this thing's bad, I'm not going to use it or I'm going to build my own. But when I see people like that using Grok Bot, it gets me really excited because I'm like,

27:22they get it and they're using Bot as an orchestrator. They're using Bot as an orchestrator for cursor cloud agents or their own agent setups. Maybe they're, you know, again, connected to a tail net and they're kicking, they're using SSH and they're kicking bots off, you know, in, in maybe a dev box, I don't know.

27:37But they're using Bot as this orchestrator and as this glue. And no matter who you are, right, you can get value from just connecting all these different Services and basically directing context, but you might have a different, a different take on that.

27:53Like coding workflows basically, I guess. Yeah, for me, again, it, a lot of my coding workflows happen in, in projects. So, for me, I think the, the value of, of Grok Bot is really the fact that you have all these different connectors and, I, I talk about this in my talks and my posts that Grok Bot is kind of like the outer loop. So it's, you know, it, it's going out and getting, getting the context, context for the work that I'm doing,

28:27in a way that I would otherwise would do myself. So. You know, classic examples like, you know, like going, attending a meeting, your meeting is talking about some work thing. and so now Grok Bot can actually attend the meeting, it can get the context for itself. I can say, you know, okay, you know, take meeting notes, but then at the end of it, if there are any action items for me, go off and like actually spin up a project and like work on those things,

28:52and then come back to me and show me some videos of, of the work that you did. or, you know, like look for feedback on Grok Bot for, look for feedback about Grok Bot on X, and then, you know, actually go off and, and work on them. So I think these tools are just work really, really well together.

29:12But yeah, I think, yeah, I like to think of Grok Bot as my, as my teammate. Yeah, 100%. Teammate, shared context. I think it's just, you know, some people, it, it, you can get complicated with all of these workflows, but really in many ways, it's the simple things that stand out for me of like,

29:28I don't have to ever search Gmail ever again. I don't have to ever like, if there's a tweet from, you know, I don't know, 10 years ago or something, you know, that I want to find, I can just be like, yo, Grok, go find that, that, that for me, and it'll just do it, and it's actually quite amazing. So, just the simple things of connecting these tools and then using Grok Bot for like a really souped up like search, or,

29:50oh, here's, here's another really great one. This is, this is underrated. So like as I do a lot of like marketing and launches or like keeping things in check, but there's also like engineering work behind that. For example, updating documentation, updating blog posts, writing, you know, like updating features if the features change. And so say you have like a delay or a date gets moved

30:10or you have to change the copy in something. Well, now you have a Notion doc with draft copy, maybe for tweets or something. You have a Slack group with people that don't know that things need to be updated. You have code that's now you need to go change. And you can just be like, hey, Grok Bot,

30:24send a DM to this group of people telling them that the date changed. Go make this change in Notion. Keep it in sync with this code. Go kick off a cursor cloud agent to update this thing. And then every hour check in on that Slack channel and just like keep all of that in sync for me. Yeah, there's a lot of really cool stuff you can do with, with bot and automating, you know, a lot of the,

30:44like the glue work that you would otherwise have to do yourself. and that's just like, it is so helpful for, for doing, getting work done and collaborating with your teammates. Yeah, cause I mean, there, there are times when like knowledge work is just like switching between Notion and Slack and GitHub and, and like that's the worst.

31:02And so, you can use Grok Bot to be a little clever with some of that stuff.

31:08well someone asks, what's an anti-pattern that you commonly see that should be avoided? Anti-pattern, do you have one off the top of your head? anti-pattern.

31:23I think, yeah, I mean for me it's like, you know, not being ambitious enough is sort of an anti-pattern with, with Grok Bot where,

31:32I think like a very easy or I won't say a trap, but like, you know, if, if you're not very advanced in how you use agents, you can sort of, you may only be using Grok Bot as like a chatbot, right? You're just asking it questions. And really the, the advantage of Grok Bot and having its own computer, it's very agentic. When people say agentic, what that means is that

31:55it can take, it, it can take initiative. It can do stuff. It can use tools. It can use, you can, you can use the browser. You can use the web. You can use the apps that you use. So I definitely think like, you know, if you, if, by, by being ambitious, you know, you, you, you take on this mindset of thinking,

32:14what am I doing personally that I could actually have a bot do instead? Yep. And you can get so ambitious, right? Like, you know, even, even everyday things like ordering your lunch or, you know, or reminding you to eat lunch or, you know, ordering groceries when they're running low. If you really want to, like, you can go all out and, you know, hook up your smart refrigerator to Grok Bot,

32:37automatically order the, your favorite groceries and, and things like that. Or for a work scenario, like what you're saying, you know, you can organize these projects that are much bigger than what If, if, if you were doing it by yourself, it might be quite hard. Yeah. But with Grok Bot, you kind of have this like really sophisticated personal

32:54assistant and teammate that can do a lot of the work. And it just makes you so much more capable as a, as a, as a teammate as well, because you can take on bigger, bigger and more ambitious, ambitious tasks. Fully agreed. I agree. I like that. I like being more ambitious and thinking about workflows. And if you find like you're limited,

33:12you can think about cursor cloud agents. You can think about, you know, having a, a more power, like a coding hardness that, that it can trigger. other anti-patterns like running a ton of, like, hey, I'm going to run this routine every five minutes. You should really reflect on what you're running if you're running a routine every five minutes, right? Like, it's, it's, it's just like any tool, you know, anytime you use a tool that's like can be complicated, there are good and bad ways of use, or well, good and less good or non-optimal ways of using,

33:40using it. And so thinking critically about what the tool is and how it works. also, I would say Lauren, you can, I, I, I'd be interested to hear your take on this. I don't like outsourcing communication to AI. I think largely, like, it's actually really important that you think, for yourself, both with, with what you put into the context of Grok Bot, but then if I get something out of Grok Bot and I'm going to, like, tweet that to everyone, well, it's a, maybe a starting point for my writing,

34:08but it's not me, you know? So I think an anti-pattern is just, like, slop in, slop out. Definitely. Yeah, I definitely do not like using, bots or any agent really for writing. And I think there's a reason for that, like exactly what you said, you know, for me, writing is like a form of thinking, and I find this even when I'm talking to my bots as well, that whenever I use voice mode, it comes out like a stream of quickness, and I sometimes just ramble,

34:37and I don't even know what I'm saying. I just like, I don't even, I'm just like, I'm just yapping. But then when, but somehow, you know, the act of typing or putting it into words of your own forces your brain to sort of think about what you're trying to say, because you need to, you know. It's less conscious, of a conscious thing like, I guess, typing and, and, and writing versus,

35:02just speaking whatever is on your mind. And, and so for me, yeah, I definitely, I definitely prefer writing everything myself. I mean, I'll use bots to get information for me. Yeah. Right, but I'll do the writing myself. You know, there is this really good quote, the, I have no idea who said this, and I can't remember where I saw it, but it was like, reading is, in a way, like forced meditation, because you are forcing yourself to be directly, you know, focused on this text, and I think writing is an even, like,

35:34Greater form of like focus and deep thought and deep work. I think, I think writing is very important and even if it's like whatever, what I think is, even if you're writing something in Slack, like you're writing a thank you to a coworker, like spend 10 minutes to like, yeah, I'm up with something original and unique to say, you know? I agree. Cool. At what point does using an AI agent like a chatbot mean you're leaving

36:00most of the capabilities on the table? This is a good question because Grok Bot is not a chatbot, and that's actually something we're trying to help people understand. Like, if you think about chatbot, I think chatbot is like the first version of an LLM. You know, it's just like text. Grok Bot is like an AI teammate. Like, you connect all of these things, you set up routines, you connect it to Slack, you put it in your meetings, and it like

36:18does a lot of stuff that you would have to do otherwise. So, I think if you're using a chatbot in 2026, it's still good for quick questions, but you should evaluate a tool like Grok Bot like a personal assistant, you know? Yeah, and I think we, we tried to show this in our, I don't know how many of us in the chat here watched, Grok Bot Galaxy, where, where Matt, myself, and Roshan tried to build a,

36:43company on, on livestream for three days. It was quite the adventure. But I think there's something there as well of, you know, like, kind of like what we're saying about being ambitious with bot. I'm just waiting for, and I'm sure, I think there are already people out there doing this, but literally running your own entire small business or company with Grok Bot, and I think that's like, to me, like, it's the best use case of Grok Bot,

37:08you know, and, and not just using it as a chatbot. Because if, you know, if you, if you get bot to help you with, you know, managing, you know, inbound clients or, you know, accounting, or either marketing, right, then you know, bot can really be a force, force multiplier, and let you, you know, let you and your company be very lean, and, yeah, I think, I think that,

37:34like, something like that is a very cool use case of bot. Yeah, I think as an, like, engineering-minded person, I've always, like, for the last five years, I've always tried to automate boring things, like I just hate doing manual tasks, and that's why AI is so fun, because it's like you can automate everything, which, you know, you can go overboard with that, but I have this vision of, like, all the, the lame things that aren't creative or fun, like, just get automated away, and then I spend most of my time talking to people and creating things. and I will say, you know, like, I have my own personal bots,

38:04and, like, I have expense management stuff that I do, and I used to have to sit down and manually tag expenses, and I set up a QuickBooks integration, and then I set up some, like, spreadsheet tracking stuff, and now the bot can do it, you know? It can go through my email and categorize receipts and take those receipts and put them in a spreadsheet and add up totals,

38:22and then It's like pretty great, really great. I moved, I think a meta point is that, a lot of the stuff I used to build personal software for are just now bots basically. So you can replace software with bots. What do you, you got a good question for us? Yeah. Brian's asked a really good question and, and Brian says, it would be great to see more info on how you guys would suggest to use

38:44Grok Bot for us who owns businesses that aren't run on the internet. Like, you know, like coffee shops, things like that. And maybe you can answer that one. How would you use Grok Bot to run, so, my local coffee shop, Icon Coffee, San Francisco, Potrero Hill, shout out Marcel, owner of Icon Coffee, one of my favorite places in the city to get coffee,

39:05is a huge Grok Bot user. and this was something where, this was literally two weeks after Bot launched, which is why I didn't believe this. Like, I was like, everyone's going to think I'm a liar, cuz I walk in to get a cup of coffee, and I turn right, and Marcel, who I just know, he's my friend,

39:18he's sitting there, and I see Grok Bot on his screen. And now, I have been thinking about Grok Bot non-stop at this point for like the entire time I've been at the company, and I'm like, there's no way that this guy just downloaded Grok Bot on week two, but he did. And so I was like, you know, he didn't even know I worked at SpaceX, and I was like, you have to,

39:37sorry for looking at your screen, but you have to hear me out. I, you know, I've been working on, on, on like how to talk about this product. he's like, okay, well like, you know, let's do it. So there's, there's an interview floating out there on my, my channel, but TLD he's, it was it with his point of sale system,

39:51it exposes an API. So one way he as a coffee shop owner uses it is he's like, hey, what's been selling really well, like in the last quarter? What's not selling well? What should we take off the menu? And then rather than doing the data analytics himself, Grok Bot can do that. This is actually before we had pages.

40:06So now Grok Bot could make you an interactive visualization off this data. that's just one example. You know, he told me he also used it for like some of his time sheets and like helping his employees get the hours they want. You know, optimizing some of these workflows. These are things you would have had to build in a spreadsheet or do some sort of

40:22custom stuff for. and I think he actually runs on Slack, so I should check in with Marcel. Like his, his workspace has a Slack team and there could be some really cool team bot workflows for like requesting time off, you know, trading shifts. Like you could have a bot that helps people like facilitate like, you know,

40:38shifts and hours and things like that. but yeah, point of sale systems, accounting, massive. Like bots can do all your, they can do receipt management, they can do all this other Stuff, managing people, like making things easier for people, really big wins. Yeah, and I just, and I was just looking at our connectors and we have a zero,

40:59a zero connector. We have zero, we have QuickBooks. Zero. yeah, and you can use that for, we have QuickBooks as well. We have QuickBooks, yeah. Yeah, so you can definitely do a lot of, a lot of those tasks, with Grok Bot in there. I'll hit you with, this might be, I don't know, QuickBooks team might not be happy, but you, I had my Grok Bot,

41:21you can create like a, a QuickBooks or an Intuit like application. And you know, like if you create the application, it's like in Google Cloud Console, where if you like create an, like a, an OAuth app, you can do like more API stuff. And I just told Bot to create an application and a token for me. And so like it went beyond the scope of the actual integration,

41:41which is kind of cool. so yeah. Yeah. I actually have questions for the chat as well. I'm, I'm curious, you know, for those of you in the chat who have used Grok Bot, do you have any, like, you know, cool tips to share with other people? or if you run your business with, Grok Bot, would love to hear,

42:01you know, some examples of, of what you use, Bot for. and I'm already hearing some examples here, like, someone says my bot setup helps friends weekly moonshot ideas and helping them build three amazing apps for the world, music listening, speaking languages, and a safe peer-to-peer marketplace. That's really cool.

42:26Someone also says Orwell called it, says we are also in warehousing and transportation. Shout out Ben. I just got to give a shout out to Ben Dickin at PlanetScale. We love PlanetScale. We need a database, PlanetScale. Shout out Sam Lambert. Shout out Ben. Shout out Josh. If anybody in the chat, sorry, I just had to, Ben is in the chat.

42:45So if you're going to AWS reInvent, I'll be there. The PlanetScale team will be there. Come say hi.

42:54Sorry, what other questions do you have? I was asking the chat for thoughts. So, on how they use Grok Bot to run their business. Social media has been great. That's cool. Simple content. My business. Oh, someone's using Bot to run their fantasy football teams and projections. I don't really know much about fantasy football. Is your team winning? I hope so.

43:25Also, Melissa says I use my bots for all of my reports for finances and even podcasts for upcoming interviews. Oh, that's a really good, a good one too. cause, you know, sometimes me and Matt, we get invited to, like, to do a podcast, and, I, I always like having Grok Bot, you know, go out and get some information for me. You know, like, what topic should I talk about,

43:46or anything topical on X that, you know, the topic of the week. that's a great way to, you know, prepare yourself for an interview that you're going to be on. I'll give you another one. If you have a podcast, if you're that type of person, if you're a podcaster, we're very good friends with the folks at MTS moderating the situation. Oh, yeah. and they're very good friends of ours,

44:07and they use Grok Bot very heavily. And the way that they do that, because they're an ex-native show, say they're having Lauren on, they'd be, they have Grok Bot workflows that are like, hey, go do research on at potato. Like, tell us. Also, is it potato or is it, do you just say potato? I have to ask. Well.

44:24I, I just tell for, for ease of pronunciation. I don't want ease, I want correctness. Potato is how I say it, but the actual pronunciation is potato, like, potato, like minion voice, okay. It's, it's the Japanese pronunciation. Potato. Potato. Okay. I'm educated now, I've been saying it wrong my entire life. But anyway, the way MTS uses Grok Bot is, they'll say, you know, go do research on potato, and, you know, tell us what she's been talking about, help us run, you know, prep, basically their run of show,

44:54and then they put that into a Google Doc. It's a very helpful workflow, especially X connector, really great. Oh wow, this is such a, this is such a cool, use case for a bot, but Stormy says, I built a gamified study guide for my wife's citizenship test, and she passed. That's awesome. Congratulations. That's awesome. Yeah. Well, I guess I'm assuming it was American citizenship,

45:15like, you know. Also, shout out, Glo sent me a dollar. don't stop, do not send us money on X money, just, we're good, we do it for the love of the game, we're, we're, we're good here. but thank you. there's also a cool use case, so Jeffrey, Jeffrey Van Rosum says, doing data analysis on website analytics with Google Analytics and the search

45:35console, sharing reports with Grok Bot created pages. that's also a really good use case for, you know, if you run a website and you want to, you know, optimize your traffic, like your search engine optimization or, I don't know, just, you know, analyze how people are visiting or finding your site. That's like another thing that Grok Bot can, help you with too.

45:57Here we go. One bot runs all of my AP and AR. I take it that's accounts payable and accounts receivable reconciliation, so we're doing some, doing some, accounting work. I'm consolidating all of my VA and medical records. That's awesome. Thank you for your service. Can be your legal team. You should, if you're using bot for legal advice,

46:16I highly recommend also having a lawyer. While it can expedite legal fees and maybe lower the amount of time you speak with lawyers, you should, you should have a lawyer. I'm moving from QuickBooks to Xero because of Grok Bot. Well done, well done. these are great.

46:35another one's like, well, this one, Ty Richard says, using it to manage his whole life, family of 10. Wow. Record, that's a lot. Record label, marketing agency, eBay store, budget, investing, church mission. that is very impressive. Crockbot also, just, it's also quite good for clipping, so maybe, you know, you talk about video editing, like for this podcast, it could probably do it, or this livestream, it could do a pretty good job of,

47:05finding quotes. What do you got? Ted Skeen says, reviewing medical bills against EOBs. I don't know what EOBs are. Explanation of benefits, come from an insurance company. Actually, one of the most annoying things you'll ever have to deal with is an explanation of benefits, cause it's like a 30-page PDF, which is like ...

47:22Random medical codes and stuff. Yeah. Yeah, I mean, that's the perfect use case for Asian families. It's going through a lot of the, the drudgery and, you know, the annoying parts of life that you have to get through. Oh, it's, it's open enrollment season, actually. For our, our fellow wages, our fellow W2 employees out there,

47:41you're going to have to pick, you know, your healthcare and all that. And, one of the most obtuse things, in my opinion, is like, oh, do I want a PPO? Do I want a, you know, like a HDHP? Like, you know, what would benefit? Give that to Grok Bot. Give it the EOBs, the explanation of benefits.

47:57Tell it you have a family. Tell it how much you spend. Grok Bot Actually, also you should probably chat with someone, but can help you optimize those things. They're tough decisions to make on your own. Oh, I found another cool one. Joey Dottie, who looks like a football coach, I think, or a staff member, says that he uses it for his recruiting service that he finds high school football players on X

48:20and does outreach and in three days and had over 3,000 prospects on Google. Yo, that's a really cool. Joey's crushing. Let's go. I like that one. Actually, I should have mentioned this. My coffee shop owner friend, Marcel, he has a son, I believe, son or daughter, who runs cross country and he uses Grok Bot to manage the cross country team.

48:39So like taking attendance, doing other things. So sports great. I actually love the outreach. If you were actually, I think, Lauren, if you were a recruiter, And you are trying to find good people, and you're on X. X has a lot of good people, and Grok Bot has a good X integration. So I think for anybody trying to find good people,

48:56I would be using Grok Bot on X. There are so, yeah, there's a lot of really cool people on X just posting cool stuff that they build and do and work on. and yeah, I think, I think it's a, it's a great way to do, to do recruiting for sure. I get that, I get that question a lot, which is like, hey, I want to work with you all, I want to work in tech, I want to work on these, this stuff, and my answer is always,

49:16go build cool stuff and tell people about it, and share it with people. And, oh, fun fact, when, when I was, when, when I was still a manager a long time ago, the first place I started looking for people to hire was on X. Going through my mutuals, you know, people I had met at conferences.

49:33Like, the connections that you can build on X. Amazing. Good, good question from Tristan here. If Grok Bot sends DMs or X posts for you, will it suspend your account? no, because, if you're using the integration inside Grok Bot, it will always ask for your approval before it sends a DM or a message,

49:52and that is actually aligned with the terms of service. If you're writing scripts or doing sketchy stuff, then you will get banned. And I can confirm with the X team they're on top of that.

50:05another person says, Der Vinci says that they run a film studio. Grok built their Shopify store and website design labels and turned an image into an animated 3D character in Blender. And all while he worked on something else. Pretty cool. Super cool. Yeah, I think, the Shopify, Shopify part is actually quite interesting. We have like a really cool Shopify integration. And, you know, so if, if you run a Shopify store, Grok Bot can, can hook right into it and, you know,

50:32manage it for you, order inventory. I don't know, actually don't know what it, I assume that's what you can. From what I've seen, it can manage your Shopify store. LinkedIn integration, why would anybody ever use LinkedIn? R I P, that's, that's all I'll say about that.

51:00When I go to trade shows, and when I go to trade shows and get 20 to 30 business cards, I lay them out on a table, take a pic, and have Grok Bot generate a spreadsheet in a format uploadable to Salesforce. That's an excellent use case. Yeah, so really data, data collection. I do something similar, which is if I get things like paper documents that I don't really, like, stop giving me paper documents, I don't want them, I'm going to lose them,

51:25take a picture, give it to Grok Bot, tell it to do something with it, you know? here's another, here's another one, Jim, Jim McKenzie Smith says that he just started a routine to help his daughter search for college scholarships. Oh, that's sick. Yeah, I like that one. You know, you can use, like, a lot of, Yeah, there are certain problems where in order to excel or solve the problem, you just have to be very persistent,

51:49and that can require a lot of manual human labor. For example, apartment searching, finding scholarships, finding things on the internet, finding good deals, getting reservations at places. And if you're clever and you abide by the terms of service and like make sure you do things the right way, you can use Grok Bot for a lot of these things. I've used Grok Bot on reservations, like to look for cancellations, so I can like get a ping and then like slide in last minute at places,

52:13which is pretty cool.

52:19I noticed the Grok Bot works with Apple devices only, with phone calls, messages, and so on. This is actually, not true. Grok Bot works, we have multi-platform support. You can make phone calls on any device, I believe. the message integration, is the message integration on Android yet? That might be Apple only for now. I think that's Apple only.

52:38Apple only for now, but we're working on the message integration. But we do have a lot of Android features that we support. For example, making Grok Bot the default agent, voice agent on, on Android. Wes Boss. Shout out Wes Boss in the chat. Let's go. Thanks for joining us. Can we get WebMCP? Looking into it. Anything for you,

52:59Wes. I feel like Wes would enjoy. I was talking, we were talking about some pretty cool home media use cases. so Wes, if you haven't seen, there's a, a cool tailscale, integration that just came out that allows you to host MCP servers, locally and then access those over a tailnet. so I've been talking to some folks who are using it for like managing Plex media

53:24servers, doing some fun stuff with their family. so that's, that's pretty cool. I ha, we, we'll look into WebMCP though. Wait, someone says you pronounce it Boss this whole time? Is it Boss? Wait, how do I pronounce Wes? Am I saying your name wrong? Is it, is it Boss? Wes says love you, man. I'm putting that on my, I'm putting that on my phone.

53:42That's actually a good question. If I'm pronouncing his name wrong, I feel so bad. We'll fix it in post. Let it out.

53:53Yeah, it's, yeah, it's Boss, you got it. Okay, sweet. Boss as in he's the boss. Nice. That's such a cool, cool last name. That is a cool last name.

54:04PDFs infographics. My bots turned a flashlight comparison and an in and out secret menu into a PDF I can pull up at any time. Yo, the in and out secret menu to PDF workflow is crazy.

54:23It's 8 on a Friday night. It's Friday the 13th at 8 PM and we're talking about making In-N-Out secret menu PDF split drop bot.

54:37you know, I hear this feedback a lot on the international phone calls thing. This is a very complicated problem, so I just want to throw that out there. We're, we're working through it. We haven't actually got into phone calls in certain states in the United States, so international phone calls coming, coming eventually. It's a hard problem, trust us.

54:56Can I have Grok Bot to run, run a CNC router? Is that like, is a CNC router like a giant drilling machine? What is that? yeah, it's a computer-controlled cutting and milling machine. Yes. So, you know, the way I approach problems like this is, can you connect it, find a way to connect it to the internet? Or not even the internet, but your local

55:17ethernet, like your local network. If you can get it connected to your local network, yes, you can control it with Grok Bot, because Grok Bot can access anything on your local network. So I have this project I've been meaning to do for like a couple, almost, almost like a month now. I found, a receipt printer.

55:33Oh, yeah. You know, like a thermal receipt printer. And you can get that connected to a local network. And then, because, yeah, because coding agents are so good, you just point, point Grok Bot at your local network and be like, figure this thing out. and it'll do some cool stuff. You could tell it like, every time, every time you,

55:48you, you ship a PR, you know, print, print out a, a thing. Webhook. Look at X every 15 minutes and every time someone says ...or something, you know? Yeah, that's such a cool idea. Yeah, actually, one, one, one home automation thing I did was, so I have these like Elgato lights, for live streaming, and I hooked it up so that every time I join a meeting,

56:09it just automatically turns on. Oh, that's so great. Like, I, cause I don't want the lights always in my face, right? So yeah, I have it, like, it, it detects when my camera goes active on my Mac, and then it fires off a script, and then the script controls my, my lights and turns them on. So it's very nice. I just join a meeting, it turns on, I, I leave the meeting,

56:28and it turns off. That's great. I, you know, I think, like a meta point here is like, there were so many networking things that were just blocked by, like, dude, who has the time to write code for that, but now you can just, you just do it.

56:44I think, scrape HubSpot to find the highest intent prospects, create and outreach email. And then create a list to sync to a dialer to follow up based on opens. Really clever sales use case right there. So to break that down, if you're not a salesperson, HubSpot storing leads, he's finding prospects, people that are very likely to buy things, creating an outreach email, an email to go

57:09say, hey, are you interested in buying this thing? And then a list to sync to a dialer so he can make phone calls quickly, he or she, and then give these people a call. That's perfect because what are you doing? You're removing all the boring manual stuff so that you can spend time on the phone talking to people relating to their problems and ideally getting them

57:26something that helps. Really great.

57:30I'm rebuilding my brother's business with Grok Bot. That's great. He has aphasia and can no longer do the work. I'm not sure what that is, but I'm sorry for your brother. But his work will be automated for him. It does interviews with people for him and more. That's great. That's really great. I'm sure your brother appreciates that.

57:54I'll have Grok Bot run my lighting console at my venue, love that.

58:00someone's using Grok Bot to find wedding photographers. fed Grok Bot some links to photographers whose style that fiance and them liked, and it would send them a daily list of photographers who match their style. Yeah, that's a, a really great use case for bot where you, you know, give it some context or like a Pinterest board or a, a Google Doc or a Notion Doc where you just dump down, you know, ideas that you have, and you just tell your bot, hey, you know, look at this document every day or every week and, you know, find me people who match this thing, like whether it's a photographer or

58:38a contractor that you need to hire for some, some tasks that you're trying to do. Quite useful. I would love to have phone calls in Illinois. I get, we get this a lot. There are phone, there are anti-call recording laws in these states. It'd just be like that.

58:57we build underground shelters and numerous other things. Bot has allowed us to create an entire 3D engineered model for customers. Found all the best options and made it extremely realistic. Viking shelters. Shout out Viking shelters, that's cool.

59:12Grok bought for movie tickets when you're busy is great, especially when it knows you're both off work. SAT tutors, found an SAT tutor for his son with good reviews and not to break the bank. That's great.

59:26here's a good one. How do you deal with cloud-based systems with APIs that are not super descriptive on how to pull data? Is there a bot that can reverse engineer how their APIs pull requests at work? How do I prompt it?

59:40Yeah, I don't know about the, I don't know if we should be talking about the reverse engineering part, but I think, I, I do think, yes, like bots are very capable at coding and they can figure out a lot of, a lot of things. So like just, like just what you were saying, like, you know, with, with my light automation thing,

59:58I didn't give it any manual or anything. It just, it looked through my Wi-Fi, found the devices connected to it and, it realized that this device has an API and, and that was publicly available for anyone on the network. and it just called it. So it was not like it was reverse engineering it.

1:00:18I think, it's not quite the same example here, but,

1:00:23yeah, I, I, it's, it's certainly possible. That's what I was getting at. It's, it's an engineering mindset, right? The mindset is, if you were a human and you wanted to figure this thing out, how would you figure it out? Well, you might, you know, if in the case of Lauren's light in her home network, you might like Look up to see if there's any different things you could,

1:00:40you know, any documentation online. You might try to find open source packages. You might try to probe certain endpoints or play with the hardware or write scripts that run, you know, requests against that machine. So you can, use AI, you can use bot to do these things to help you create connectors that you

1:00:56wouldn't otherwise have.

1:01:05Oh, this is cool. Somebody using Grok Bot with some local coding models. I get that question surprising amounts, like how do we do local coding stuff?

1:01:17Yeah, you definitely can. I mean, it's, I mean, you know, your bot has its own computer, so you can certainly, you know, install things in there. It can, I think not many people know this, but bot can also run commands on your own computer. So, if you have, you know, like, your own graphic card and, and your computer, you can certainly run, a local model there,

1:01:43and, and use that. and then if you have tail scale and you have multiple devices, you can, you can hook them all up and Grok Bot can control them as well. Yep, anything on your local network, anything connected to your local network, if you have a brother, like a printer, I, I print stuff when I do my What's New in Grok Bot videos, I print out a one-pager of things, so when I'm walking around, I can remind myself, and I have a bot that runs the check, and then on my local network just runs,

1:02:06fires off on the printer and prints it out, super easy. yeah, underrated. we also have, wanted to shout out real quick, some people asking, can you use this thing with T3 code? Theo, big Grok Bot fan, just want to shout out, you know, we're big fans of, of the T3 team, and, yeah, absolutely you can.

1:02:26You were laughing, what do you got? no, never mind. Have some, we definitely have some really, people doing very ambitious things in the chat. Let's put it that way.

1:02:46Can I talk about how to back up the VM's computer? Oh, wait. While you're thinking about this, can you, will you add a dedicated space to access assets like PDFs and dashboards so you don't have to throw through chat? Yes, absolutely, we have this. I just, I had to, I had to call this out. If you open up the pane on the right, you can go to your bot library, or you actually click the bot icon in the top,

1:03:07and then you have activity and you have library under your bot. And under the library, pages, files, and apps, the bot makes show up exactly there. So you can do that. Just want to let you know. What were you going to say, Lauren? I, I completely forgot. Okay, sorry. Oh, yeah, someone was asking about how to back up the VM computer. I think we're trying to, there may be some issues right now with, the, you know, not all files may

1:03:36survive as the computer gets updated automatically. So I think for, you know, anything that's throwaway, you can just leave it on the bot's computer. but any files that you want to keep safe, I definitely recommend, you know, putting it in another, like, backing it up somewhere. Like, you know, you can put them on GitHub, you can put it in

1:03:56Google Drive, Dropbox. If you're, if you're, you know, if you're back forward, give it object storage, give it Cloudflare R2, give it Vercel Blob storage. I do that stuff. People, people with media workflows ask me all the time, they're like, "Hey, you know, I'm dumping gigabytes of stuff on my, on my Grok Bot." I'm like, "Yeah, just connect a bucket and let Grok Bot rip on that."

1:04:20How do you know what you can trust Grok Bot with? Great question. I have a video coming out on this soon.

1:04:26You, Grok Bot gives you secure ways to enter certain information, for example, like passwords, such that Grok Bot never sees the password. And so anything that you could, would give to a password manager, you can be comfortable giving to Grok Bot. That being said, I think if you treat Grok Bot like a person, you know, you can also think like, hey,

1:04:45would I be comfortable giving a person like my social security number? Like, maybe not, maybe you don't even put that in a password manager. If you're cool with putting in a password manager, Grok Bot has evolved, it has a password manager, and it can deal with those, that information, but you should never, what you should never do, Lauren, is paste really sensitive information into a chat, ever. Because that's like using a chat here, right? That information gets stored in plain text somewhere,

1:05:08and you should never do that. So the information you can put in Grok Bot's vault is very secure. The information that you send through in a chat is not secure at all, and you shouldn't do that. I mean, it's still secure, but like, it's, it's secure, it's secure to put some, you know, you should never put something in your terminal,

1:05:24really, you should never put passwords into a terminal or in a chat, right? So, yes. here's actually another good tip, good tip that visionary Vito shared. Grok Bot action button, crazy useful. Not many people know. Oh, yes. if you have like a more modern iPhone, I actually don't even remember where the action button is. I don't really use it, but you can go to your I don't remember where the action

1:05:47button is, it's on the side. this one? Yeah. Maybe you don't have an action button. I do, I do, I do. But yeah, I, I just, I did hook it up. but yeah, you can, you can go to your settings and update your action button, and then you can, you can, use shortcut and then you search for Grok Bot and then you can start a voice chat. So that's really handy for, you know, you're on the go, and you just want to quickly shout, you know,

1:06:14like a task to give your, a task to your Grok Bot. just you, you hold the action button down and that will start up Grok Bot on a call and you can just start talking to your bot. Very, very useful feature.

1:06:28Where to cop the Grok Bot sticker merch at the moment, show up to an event, or become a, a bot ambassador. We're growing the community, so recommend. Grok Bot on the Apple Duo is incredible. Shout out the design team and the engineers that are making that a good experience. that's a, it's a tricky, tricky one.

1:06:52what's the coolest company use case you've seen so far with Grok Bot? Are, are you asking chat? Are you asking? I'm also a chat. What's the coolest company use case you've seen? Mr. Gomez. Oh. What is, well, Gomez, Mr. Gomez, can you clarify, like, use case within a company, use case building a company? wait, that's a pretty cool use case.

1:07:12We built a company. Building a company with Grok Bot would be pretty, pretty sick. I've seen some cool stuff. I've seen a lot of cool stuff. I'm trying to think. Some of the stuff on here was pretty good, like salespeople, like, I guess if you're a high school football coach, you work for a school, like you work, it's a professional use case. We saw a high school football coach who was doing his recruiting,

1:07:31finding interesting people on X, finding prospects on X. That was pretty great. I use Grok Bot for, like, editing videos. I think that's cool. You might think I'm a dork, but, like, I use Grok Bot to kick off cursor cloud agent instead of video. lots of cool stuff.

1:07:50Model development versus bot development, we just do both. We have a lot of people. We have people working on models. We have people working on bots. Like, we're cranking. We're just trying to do the best we can. we've been building shelters, shelters with bot. We see, we see you liking shelters. I appreciate you being in the, in the chat.

1:08:07An engineering drawing company. We got another really good question from Signal, S I 5 No. they ask, question, which of your shows or programs can I review to give myself an onboarding or ramp up to Grok Bot? man, actually, you've worked on a really cool docs page for Grok Bot. Yes, yes. we actually redid our, our docs page.

1:08:29I also try to put out intro Grok Bot content. I've been a little busy with some other things at the moment, but docs, x, docs dot x dot AI. Slash. Can you, can you allow me? Sorry, you're a mod, but I have, I have some aggressive auto-modding turned on. Docs.x.ai slash Grok Bot slash overview. We redid our docs, so we're working to improve those. I'll have some more tutorial content out shortly,

1:08:56and then releasing lots of videos. And if you follow the team, if you're on X and you follow Lauren, you'll start to find some other people that just put out really good content. Eric Z, shout out Eric Z, great for Grok Bot content.

1:09:10All caps, thank you. Appreciate it. Appreciate it. How to use Grok Bot for governance at work, Big Pharma. I don't know what Big Pharma governance involves, but if you tell me more about it, I'll answer you. Oh wow, this is a really cool use case. I built Master Mechanic, a Grok bot that diagnoses symptoms,

1:09:31walks you through the fix, and finds the right parts. Nice. My truck wouldn't run, and now it runs reliably. Wow. Whoa, okay, that's sick. That is mind-boggling to me. How does that work? Do you can you connect your truck to the internet? Like, how is your, or are you just giving it symptoms? I see. I think, yeah, I imagine you could probably, like, get on a call with your bot and go, hey,

1:09:50my car stopped working. So, I have a motorcycle, and I do some work on my motorcycle, but I haven't done work on it since I've had Grok bot, and I feel like that would be perfect voice call use case. and then also, you know, what's a big pain is, like, maintenance records. Like, remembering when you got the oil changed or replaced the tires. Grok bot could keep a spreadsheet of all the maintenance you do, and then also look at PDF manuals of, like,

1:10:12when you're supposed to do maintenance. That's like a foreign concept to me, because I, I just, I just drive a Tesla, so it, it kind of made me feel. Well, you know, until some, I'm a, I just, I have a, I have a truck that's not a Cybertruck, and I have a motorcycle. And neither, and those things both need a ton of maintenance. They're not Teslas, so,

1:10:30can confirm. Is there an SDK for Grok Bot? Dang, that, I wish there was an SDK for Grok Bot. That's a hot topic, though.

1:10:42here's, here's an interesting one, not really Grok Bot, but starting from scratch, how would you become an engineer today? what do you think? Yeah, I think it's a hard one. I think, there's both, you know, pros and cons to agents. obviously agents are very good at coding. They can build anything that you ask them to,

1:11:03but they're also really great teachers. I think if you ask them, you know, you can, you can, actually I saw this skill recently that Jane Street, a financial company released, and I think they call it like Socratic Tutor. That's a, it's a really cool skill. And basically what it, what that skill does is it gets your bot to Use the Socratic method, to kind of teach you any, teach you anything. So, I would definitely make use of that, you know, you can use this with Grok Bot, for example, and say like, hey Grok Bot, I'm trying to learn this engineering concept,

1:11:38I don't know what a compiler is, for example. Can you use the Socratic method and teach me? and I think that's, that's definitely where I would start is, you know, using Bot in that way to, learn, you know, build, build little projects with it, build the same thing multiple times. I often find that the, the times where I learn the most is when I just build the same project multiple

1:12:02times, and each time I learn something new. So, well, I think, you know, you're onto, you're, I agree with your statement. And if, if you take a step back and you think, what does it mean to be an engineer? You know, a lot of people historically have thought, to be an engineer, you write code. Well, engineering actually isn't about just writing code,

1:12:20and it's becoming less about writing code, many would say. It's actually about thinking and solving problems. And so the question then you're asking is, how do I learn to think? And learning to think is something that's unique to the individual, but it's kind of a chicken and the egg problem because you learn to solve problems by solving problems. And so if you think about AI as a tool that enables you to

1:12:43do cool things or even learn, then you use AI. And I wish, I wish so, I wish I had AI like when I was in college because it's like, you just open up a chat and you're just like, hey, explain this concept to me instantly. You just know what the concept is, right? Like, do you remember like coming to a problem and just being like,

1:13:00I don't know what this is. Like, dang, I'm going to have to go on Stack Overflow. I'm going to have to open a textbook somewhere. And I'm going to have to spend hours trying to figure this thing out. Now it's just instant. And so there, you can be lazy, unfortunately, and I do this, I'm very guilty of it, and just like,

1:13:15like vibe code slop, right? And you can stitch together things. But when you're lazy, what you're doing is really just being, you're not taking the time to think about what the problem is and what the solution is and be pedantic in conscientiousness and bridging those two things. And so I think being an engineer is just really

1:13:33using AI in a, in a very intentful way. Are people just talking smack about me in the chat? Like what's Oh, I can't say this user's name. But they said, I think my name is causing me to not be taken seriously with my question. I, I can see Lauren. Yes, that is true. You are not being taken seriously.

1:13:52Fortunately, we can't say your name on the live stream. Oh, hey, I don't know how to pronounce, Kenobi, is that it? one of our Japanese ambassadors. Oh, Kenobi. Thanks for joining. Fun fact, actually, if I'm not wrong, Kenobi was like one of the OG Cursor supporters. OG. He came to the Cursor office. Yes. Back in the early days and

1:14:14about Cursor in Japanese. Huge shout out to Kenobi for, you know, being one of our OG fans and being with us all this while. It's so, it's so cool, sidebar to just be streaming and thinking nobody's watching and then I look at the chat and I see people I know. I see Bendikin, West Boss, Kenobi, like all these amazing people and some other

1:14:36folks that have been supporting us for a long time. Really cool.

1:14:41sun, sunshin, no, I, I can't really speak Japanese. I did try to study it when I was younger, but, no, I'm, I can't. Obi-Wan Kenobi, I like that one. I definitely can't speak Japanese, so, sorry. Even a little bit? Well, now you know one word in Japanese. Potato. Potato. I know one word. I, I can't speak Japanese.

1:15:03Really, my only, relation to Asian culture is that I love, Chinese chicken rice. And Lauren and I had dinner this evening before the stream, and I had chicken rice. She was judging me because I poured, my stock into the chicken and rice, and she was shooting lasers out of her eyes at me the entire time I was eating it. It was like the equivalent of putting ketchup on steak,

1:15:22is what I told Matt. So, for those of you who don't know, definitely go try this dish out. It's really good. For those of you who don't know, Lauren is Singaporean. Yeah, I was, I grew up in Singapore. So, we have this dish called Hainanese chicken rice. I think if you just look Singapore chicken rice,

1:15:36you'll find this on Google or ask, ask, ask Grok Bot, actually. and see whether there's any restaurants around you that serve it. It's really, it's a really delicious dish. you know, the rice is cooked with a bunch of stuff, I guess. It tastes like chicken, ginger, scallions. I've, I've made this before in my rice cooker.

1:15:53I have a, cuckoo. Do you know, do you know a cuckoo rice cooker? Cuckoo? I don't know how to say it. No, I don't. It's a really great Korean rice cooker brand. But you use like rice, chicken stock, chicken, ginger, scallions, a bunch of other stuff. White pepper. and then the chicken is super tender.

1:16:10It's like really delicious. So good. So good. Dude, we're just talking chicken rice on Friday the 13th here. It's 8:30, PST. Sorry, Sam. Sam says we're making him hungry.

1:16:30I need to tighten up my auto mods. I have some moderation settings I need to tighten up. Well, do we have any, I don't know, we've been, we've been at it for over an hour at this point. I feel like it's been like an hour and change. Maybe we're kind of running out of questions.

1:16:50Maybe, maybe we can just do like a couple, the last couple of questions. Yeah, we'll take a couple more questions. Or we can just keep it casual. Yeah, for, if chat has anything, you know, that they really want to have an answer to, throw it in the chat right now. Otherwise, we'll, we can, we can start to wrap it up and we'll just have some fun

1:17:08for the last bit here. Lauren, do you have any plans this weekend? What are you getting up to?

1:17:15well, tomorrow morning I have to catch my flight back to Orange County. So, hopefully the FAA has lifted the flight. Yeah, well, we're gonna have to monitor the situation. We'll have to monitor that situation for sure. but then I think it'll be a bit of rest, maybe work on my side projects, go walk our dogs, drive the car.

1:17:43Not sure, actually. Okay, good question. Yeah. I'll have to think about, maybe go outside and touch some grass. Yeah. You know? I need some of that. Yeah.

1:17:55Have Grok Bot fix the FAA. Yes, FAA, if you... Actually, you know what, speaking of FAA, someone said this, I, I, it's been stuck in my head, but someone said, I can't remember what the tweet said exactly, but But like, pronouncing F A A like the TikTok sound effect. Now I can't stop saying it. I need to get sound effects, I need a sound effect board so I can just be like,

1:18:20Grokbot needs to fix it, for sure. Do we use, someone asked me if I use FSD or self-drive. I do use FSD a lot, sometimes just to feel alive, I will, I will drive my car.

1:18:34and then I'll regret it. but, yeah, fun fact, I do like driving, actually. maybe it's because I was born in Singapore, where, you know, so fun fact about Singapore is owning a car is extremely expensive because of something called the Certificate of Entitlement. you know, any Singaporeans in the chat will tell you that that's like one of the worst parts of car ownership because the,

1:19:00you, you have to get a license or, a certificate to actually own a car. And a lot of times the certificate is actually more expensive or as expensive as a car. So owning a car is like extremely, extremely expensive. It's very much a privilege. so for me, you know, now being living here and

1:19:18cars are of course more affordable than Singapore. I do like driving. It's, you know, it's like very, it's quite fun. I love driving. especially out of the city. Yeah. You know, when, when you don't have a lot of, crazy people, honking at you. yes, I did some research on this. I visited Singapore last year.

1:19:37Actually, very fun place. I would love to go back. And I have a Toyota Tacoma that in the US is like, I think in Singapore it would have costed 80 to 100,000 dollars to own the same vehicle. It's like between 30 and 40,000 dollars, in, in the United States. So, yeah, like that, that tax is no joke. and it's one of the reasons that the Singaporean streets have such little

1:20:00traffic, or they seem very clean. They have a lot of traffic. Oh, they have a lot of traffic? All the grabs? Most cars are rented. yeah, so, this weekend, I might actually try and touch some grass. The problem is that we're dealing with this, like, El Nino situation in California at the moment, so I think it's supposed to pour all weekend. So, I actually might hit, my buddy, good friend of mine and fellow poster on X, Creatine Cycle, and I might hit, we might hit a workout tomorrow, actually. So, you might find this, I don't know his Atlas, Atlas, but, yeah, he,

1:20:36his, his arms are scary. He posted a picture, he came, we had an X Creator Connect event last night, and he came and he took, he just mogged Grok Bot, and then he took a picture, if you look at his X account, he's flexing on Grok Bot right now. I commented, you out-angled a sphere, so, so I might,

1:20:57we might hit, we might hit a workout. We scroll down. He posted about it somewhere. Damn. There you go. Oh, there?

1:21:06What the so yeah, we had a, an event for X creators last night. it was pretty good. Is that a real background? Yes, we are in a real location. This is, it's a secret, secret studio. We're in a secret studio. Is it very close? Are you a gamer? Do either of you play League of Legends? I do not game. I, have a very addictive personality, so I try to keep that focused on things that are productive or that I deem productive, which is like helping you all making videos and,

1:21:32and then when I'm not on my computer going outside. but. Wait, Matt, a really important question. Melvin asked if he frame mogged you. He did not frame mog me, no. I'm, don't, wait, I'll clip this and send it to Jayden. Atlas is a friend of mine. I've known him for a few years. I'm not going to say I'm bigger than him.

1:21:54however, from a purely height perspective, I am taller than him.

1:22:00and I may outlift him in a few, few lifts, but, Shout out, shout out Atlas. I,

1:22:09I do, I do play some video games. well, I haven't played in a long time, actually, because I don't know why, but somehow, like, using Grok Bot and building stuff is actually, I find it more fun than building than video games. It feels like it, actually. But in six days, from now, when GTA 6 is out, I'm definitely

1:22:28playing that game. and I will probably take a day off. Good. So, I am, I am looking forward to, to GTA 6. Pick up that fake plant and show us it is real. We're gonna break the, like, I, why do you want me to, we're in a real studio, like this is a place.

1:22:53No green screen here. I'm, I'm a very good AI, Matt, you know, as,

1:23:02Yeah, look forward to Grok Bot stand up. Someone whose name I also cannot say on screen asked about GTA 6 integration. I actually thought about that. I think it'd be really cool when, when GTA 6 is out for someone to build like a mod where you can, you know, I, I'm sure, I think the game will have like a in,

1:23:18like a in-game mobile phone, cause they have this for GTA 5 as well. And it'd be really cool if you could somehow like, maybe someone can, you know, mod it to add a Grok Bot app in there. That you can actually talk to Grok Bot in the game. That would be so incredible. So, if there are any modders out here, definitely please, build this.

1:23:38Also, mic quality is excellent. I saw that come through, so that's good. We fixed, we fixed the mic quality early on.

1:23:47I was hopeful we hit 28k views, Lauren. That's pretty good. Nice, 28k views. I mean, considering we gave no heads up whatsoever, just like, we just YOLO'd it, and it's, it's almost 9 PM, yeah, Friday the 13th, and on the East Coast it's midnight, and y'all are tuning in to us asking us really great,

1:24:06actually some really great Grok Bot questions here. Be sick to have Grok Bot to clip your GTX 6 gameplay. I bet you could do that if you had a capture card that's connected to the internet. I hope GTA 6 has, I hope GTA 6 has a work simulator. Work simulator is crazy, bro. Create shareholder value, there's your, you don't need a simulator.

1:24:314:39 AM, dude, you're locked in. You, you're, either go to bed or you just woke up and have a cup of coffee, Gregor. Oh, wait, here's a question for you. Chromatic Coffee or Icon? What? Chromatic Coffee's a deep cut. I really love Icon. It's, really great. They do their own roastery. It's just very much a small local shop.

1:24:52but Chromatic Coffee is also pretty goaded. I, I haven't tried their beans in a minute, though, so.

1:25:03Post All In Summit view it. Thanks for coming from the All In Summit. We appreciate it. This is two hours in right now. Holy cow. Wow, it's been, it's been a while. I've actually, this has been fun. It has been. we, I think we'll definitely want to do this again at some point. I'm down. but, yeah, I think we had a lot of fun on this podcast. Thank you everyone on chat for

1:25:26joining us on this short notice on Friday the 13th. Hope you had a lot of fun and, hope we answered your questions. It was so great hanging out with you all. I also just, I keep saying this on my videos, we hear you, like Lauren and I, we're on X all the time, the entire team's on X.

1:25:43We're listening to your feedback. We know there's been a lot of feedback lately about efficiency and improvements to the harness and things that are changing, and that's why I've been trying to do my best, Lauren's been trying to do her best of just being online and being present and just letting you all know that, like, we're there for you because we want to be

1:25:57the company that, like, listens to our users, and that's important. So. Yep. And yeah, we can't always answer, you know, every single reply or mention that we get, but we're definitely listening our bot to, you know, gathering a lot of information. So keep the feedback coming, you know, keep using Grok Bot, give us, you know, all of your suggestions, your feedback, your feature requests, and we'll, you know, work on them with the team and we'll continue making Grok Bot the best

1:26:24assistant ever. Awesome. Alright, with that, thank you everyone. Yeah, thank you. Bye.

No line in this video contains that word.

Where these words come from. This is the caption track YouTube holds for this video, uploaded by the creator. We read it, tidied the line breaks and laid it out so it can be read. The plain text version is at https://viewrankai.com/tools/youtube-transcript/doLKqG8TefU.txt.

All rights in this video belong to Matt Palmer. Watch it on YouTube. If this is your video and you would rather this page did not exist, tell us and we will remove it.
