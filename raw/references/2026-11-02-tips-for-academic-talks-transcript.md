# 錄影轉錄：My road of becoming an ML YouTuber — Tips for Academic Talks

- 講者：Hung-yi Lee（李宏毅）；語言：英文。講者在 00:03 自述場合為 New In ML workshop。
- 來源：使用者於 2026-11-02 提供的錄影 `Unknown.mp4`（30 分 31 秒，1280×720）。以 ffmpeg 抽出 16 kHz 單聲道音訊，用 faster-whisper 1.2.1（模型 `large-v3-turbo`，CPU int8，beam 5，VAD 過濾，語言固定為英文）轉錄；每行前的 `[mm:ss]` 是該段落在錄影中的起始時間。
- 這是自動語音辨識結果，未逐字校對：人名可能拼錯（例如 "Misaka Makoto" 應為御坂美琴 Misaka Mikoto），少數語句有辨識誤差。引用前請對照[投影片文字](2026-11-02-tips-for-academic-talks-slides.md)；需要精確原話時回到錄影時間點核對。
- 講者在 02:07 說明開場之後改由 TTS 合成語音朗讀講稿，因此之後的用語反映的是寫好的講稿。
- 存取記錄見 [`2026-11-02-tips-for-academic-talks.json`](2026-11-02-tips-for-academic-talks.json)。本檔是來源快取，不是教學規範，也不經由 `sync-transcripts` 管理。

## 轉錄

[00:03] Hello, everyone. I'm Hong Yili. It is my great pleasure to give a talk at the new in-annual workshop.
[00:12] When I received the invitation from the workshop, in the beginning, I didn't know what I should talk about.
[00:19] So I asked my graduate students, what do you want to learn from me?
[00:24] Some students say, we know you are good at giving lectures. Perhaps you can tell us how to do a presentation.
[00:32] It seems to be a good idea.
[00:35] Even though you do not plan to get a faculty position at the university as a researcher,
[00:40] there are many occasions where you must give a presentation.
[00:45] For example, you have to do oral presentations at conference, and you need to give job talks.
[00:54] So I decided to share some of my teaching experience.
[00:58] I hope my experience can help you prepare your presentations better.
[01:04] In this talk, I will not tell you how to become a TED speaker.
[01:09] I know I will not teach you some advanced skills.
[01:14] For example, everyone knows that to make an impressive speech,
[01:18] you need to say something interesting or tell a good story.
[01:22] I will not tell you you have to become humorous or a good storyteller.
[01:30] It is for experienced speakers.
[01:33] For most students, before becoming an expressive speaker, your first step is not to give a terrible presentation.
[01:41] In this talk, I'm going to tell you some very practical tips, so you will not offer a terrible speech.
[01:48] The tips are not unique.
[01:50] I believe most senior researchers know these tips, but not all the students know them.
[01:56] So I think it is worthwhile for students and young researchers to understand that.
[02:01] Before I start this presentation, there's one thing I want to let you know.
[02:07] I will use a text-to-speech TTS synthesizer to do this speech.
[02:13] I hope you can understand my English better in this way.
[02:16] I hope you like this presentation style. Thank you. Let's start.
[02:34] Hello everyone. I am Hung Yi Lee. In this talk, I would like to share my experience in teaching
[02:40] and how I become a YouTuber. Based on my teaching experience, I would like to share
[02:46] how to give a high-quality lecture. Let me introduce myself first. I am an associate
[02:52] professor at National Taiwan University. My research is mainly focused on speech processing
[02:58] as well as natural language processing.
[03:02] The ultimate goal of my research
[03:04] is to let the machine be like a human.
[03:07] With a small amount of labeled data,
[03:09] a machine can learn to understand speech.
[03:11] I recently spent a lot of effort on a project called Superb.
[03:16] In this project,
[03:17] what we want to do is the speech version of self-supervised learning.
[03:21] We all know that self-supervised learning such as BERT in the NLP field is on fire.
[03:26] So we want to bring self-supervised learning to speech. We made a self-supervised learnings
[03:33] benchmark corpus. Verify how self-supervised learning models perform on different speech
[03:40] related tasks. I placed this superb projects website here for your reference. Some of the
[03:45] students here might not be working in speech processing, but you may also know who I am
[03:50] because most students know me as a YouTuber.
[03:54] I have a YouTube channel with more than 90,000 subscribers.
[03:58] As long as you search for my name on YouTube,
[04:01] search for my name on YouTube,
[04:03] I'm sure you can find the channel.
[04:06] This talk will be divided into two parts.
[04:09] In part one, I would like to share my teaching experience.
[04:12] For the second part,
[04:13] I would like to share some tips for academic talks.
[04:17] Let's start with my teaching experience.
[04:18] I hope that my teaching experience can bring some inspiration
[04:22] for your future course preparation or speech.
[04:26] Back in 2014, I began teaching at National Taiwan University
[04:30] about my first lecture.
[04:33] I bet you wouldn't believe that.
[04:35] My first lecture has completely unrelated to machine learning.
[04:39] The first lecture I taught was electronic circuits.
[04:42] Why would I teach electronic circuits?
[04:44] When I just went back to teach in Taiwan,
[04:47] The department told me that
[04:49] there was a vacancy for teaching electronic circuits.
[04:52] I didn't know what to teach at that time.
[04:54] So I just said yes.
[04:56] Let me teach electronic circuits.
[04:58] I knew nothing about electronic circuits at that time.
[05:01] Usually, I had to cram all the things up in one night.
[05:04] Right before my electronic circuits class.
[05:07] And then I gave what I have learned to my student.
[05:10] Actually, I was feeling very uneasy.
[05:12] Because I knew almost nothing about electronic circuits.
[05:15] I am very worried that students would give bad comments about the course.
[05:20] It is quite amazing that the feedback was actually pretty well.
[05:24] For example, a student said that the professor is brilliant.
[05:28] He can read our minds.
[05:30] He can predict what I am thinking.
[05:32] Why did students say that?
[05:34] That is because in my class one often said,
[05:37] I believe you are confused about this equation, right?
[05:40] I know why.
[05:41] Because.
[05:42] Because you have misunderstood this formula.
[05:44] you take something in the wrong sense. But why would I know what can confuse the students?
[05:50] Because in fact last night I was in the same place. I had stuck for a couple of hours.
[05:55] That's why I know which part may make the students confused.
[06:00] Some students gave positive comments because I had made this lecture become interesting.
[06:05] How? To be honest, I do not think Electronic Circuits is an interesting course.
[06:10] In Electronic Circuits' textbook, there are a bunch of circuits.
[06:15] Then you have to calculate voltage or current inside each branch.
[06:19] Quite boring, isn't it?
[06:21] If I were a student, I would not want to listen to this class.
[06:25] Since it is torture to me, how can I force my students to listen to such a boring class?
[06:31] So I have to figure out some ways, making this course more interesting.
[06:35] So I tried to give more examples
[06:37] about how the circuits in the textbook are applied in our daily life.
[06:41] Or I try to connect what I am teaching to news.
[06:44] Or even combine with anime.
[06:46] I have started to talk about anime
[06:48] since my first course.
[06:50] This is Misaka Makoto.
[06:52] Do not know Misaka Makoto who is.
[06:55] It's okay.
[06:56] It doesn't matter.
[06:57] In the lecture, I told students the principles of Railgun.
[07:01] This is my first teaching experience.
[07:03] to the following year. I finally have a chance to teach what I want.
[07:08] So I started to teach a machine learning related course.
[07:12] But, to be honest, my machine learning course does not receive good feedback.
[07:17] The video of this course isn't public, so you can't find it on the internet.
[07:22] I found a lot of my students commented. The lectures are difficult to understand.
[07:27] I am confused why it would be like that. If this course is my first teaching lesson,
[07:31] when a student said he can not understand.
[07:34] I might think he was not paying attention.
[07:37] That's why he didn't understand.
[07:39] But the problem is when I taught electronic circuits,
[07:43] students' feedback was very positive.
[07:45] But the situation is different on machine learning course.
[07:49] Students commented it is difficult to understand.
[07:52] Then I figured out the reason.
[07:54] Compared to the students,
[07:55] I am more familiar with machine learning.
[07:58] Why is being familiar with a subject a problem in teaching?
[08:01] Because when I was teaching ML, I didn't try to think about what kind of problems students might encounter.
[08:08] Unlike electronic circuits, I am in the same state as the students.
[08:12] So I know what problems students will encounter.
[08:15] But in the ML lecture, I didn't try to figure out the problems students may encounter.
[08:20] Another key problem is, when I was teaching my first machine learning course,
[08:25] I often talked about the core technology as soon as I got started.
[08:29] Directly go to Mathematic Calculation, Theory, and Definition.
[08:34] Not every student can accept this kind of teaching style.
[08:37] I think machine learning is very cool.
[08:40] So I can't wait to share its advanced concepts right away.
[08:43] However, for some students,
[08:45] maybe ML is just like electronic circuits.
[08:48] They have no idea what it can do.
[08:50] He can do.
[08:51] They didn't get the interesting parts.
[08:54] Based on these experiences,
[08:56] I started thinking about how to make machine learning more interesting in the next year which
[09:01] is 2016. As you know, in 2016, besides AlphaGo, there is another popular software with Go in its
[09:08] name. That is Pokemon Go. At that time, Pokemon Go was really popular all over the world.
[09:17] So I try to take Pokemon as examples in my lectures. Most of the examples I gave in my
[09:22] entire lectures in 2016 are related to Pokemon. For example, the first example in the lecture
[09:30] is about how to use linear regression to predict Pokemon's combat power. And another example is
[09:36] using a generative model to create new Pokemon. So far, I have not talked about anything related
[09:43] to becoming a YouTuber. Then why would I become a YouTuber? Here is the story. I have all the
[09:49] recordings of my lecture, even including electronic circuits, I recorded my courses from
[09:54] the first day of teaching. Then why do I want to record the courses? Because I thought that
[10:00] maybe I could listen to my own lectures in the future so that I can improve my teaching skill.
[10:05] But in fact, I am too busy. I never have time to truly do that. On the other hand, because of
[10:14] AlphaGo, many people in the society want to learn machine learning or deep learning.
[10:20] Then there are a lot of invitations to give a lecture.
[10:23] So I then decided to public my lecture.
[10:27] Let those who want to learn.
[10:28] To have a more convenient way.
[10:30] At the beginning, I put my lecture on my personal website.
[10:34] That one day, I found putting it on YouTube is easier for me.
[10:38] That is why my lectures are on YouTube.
[10:40] I never thought to be a YouTuber.
[10:46] Accidentally this channel has more and more viewers.
[10:48] It has around 90,000 subscribers so far.
[10:51] and more than 8 million views
[10:53] because I gave many examples of Pokemon in my lectures.
[10:58] So some people call me a Pokemon master.
[11:00] But in fact,
[11:02] in order to give this speech,
[11:04] I particularly opened up my Pokemon Go account to check,
[11:07] found out that I am just level 6,
[11:10] can't even go to gym.
[11:13] All right, that's all the story about my teaching.
[11:16] In the following part,
[11:17] I would like to share some tips for giving a talk.
[11:20] One is for you to decide what to talk about.
[11:23] When preparing a talk, how to pick what to talk about.
[11:28] For the second part, suppose that you have already decided on the content in your talk.
[11:33] Then how to present your content.
[11:35] To let the audience better understand.
[11:37] Before we start, please keep in mind all of the tips come from
[11:40] a fundamental principle.
[11:43] What is that fundamental principle?
[11:45] Put yourself in your audience's shoes.
[11:47] This is why I spent so much time in the first part
[11:52] to talk about my electronic circuits and ML teaching experience.
[11:57] I want you to know whether you think as an audience is an important thing.
[12:01] If you can master this principle, the following tips will not be mattered.
[12:10] On the other hand, if you do not get the idea,
[12:13] even if you follow all the tips, you might also fail.
[12:16] So remember that all the tips comes around a basic principle
[12:21] Put yourself in your audience's shoes.
[12:24] Okay, we got this.
[12:26] But how to do it?
[12:27] I think, at least, one thing you can do is to change your mindset.
[12:32] Because I found that students tend to have an incorrect attitude.
[12:35] Some students think in this way.
[12:37] I am so glad that my paper got accepted by NUR-IPS.
[12:41] I have to give a 15-minute oral presentation.
[12:44] What should I do?
[12:45] Anyway, I simply say something around 15 minutes to fulfill the requirement.
[12:49] This is not right. What would be a better option? Instead, you can think that. I have 15 minutes.
[12:57] What will the audience take home? What kind of message I would like to deliver?
[13:02] Now we are at an academic conference. What you want to tell is. I have a paper. There's a novel
[13:08] idea that I wanted to let everyone know. I'm trying to share with the audience a new concept,
[13:12] a new idea, or a new model. How to make sure your audience can receive your message.
[13:19] i think the best way is to get some feedback if you are a student if you're going to give a talk
[13:25] at an international conference my suggestion is presenting your speech to some people for example
[13:31] your lab mates before attending the conference after that collect feedback from them
[13:36] of course you can present to your advisor that would be another good option i will always rehearse
[13:42] with students before my students present at international conference but i know in fact
[13:47] that not every professor will do this. Assume that your advisor is not going to rehearsal with you.
[13:53] It's okay. You can present your talk to your lab mate and let them give you feedback. Let your lab
[13:59] mate play the role of the audience, tell you that they heard and what they don't understand.
[14:04] Also, I suggest that the guys who rehearsal with you is better not to be familiar with your work.
[14:10] I know people usually practice with the co-authors of the paper. What is the bad thing when people
[14:15] familiar with your work play the role of the audience. For people who are already familiar
[14:20] with your work, they will not be able to mimic the audience who has no idea about your research.
[14:25] They would not know what would an audience think about the first time listening to this
[14:30] presentation. Okay, besides the principle, I have some practical tips that you can directly apply
[14:38] to decide what to talk about when you prepare your talk. What kind of factors will affect your
[14:44] content. There will be two aspects. The first aspect is who your audience is. Let's begin with
[14:50] the audience part. Alright, we just talked about the principle of giving a speech. Keep in mind
[14:57] that you give the talk for your audience. Based on the principle, the first step for preparing a talk
[15:03] is to understand who your audience is, what kind of background they have, then determine the content
[15:09] of your presentation according to your audience. For example, when you are about to report your work
[15:15] that you do in research, which use transformer as model, assume your audience is very familiar with
[15:22] deep learning. Everyone knows what transformer is. You don't need to explain that. There is a
[15:28] self-attention, fully connected network, and residual connection, and so on. You do not need
[15:35] to explain this, because everyone knows what it is. But if today your audience knows nothing about
[15:41] deep learning, then when you talk about transformer you need to be very careful. Maybe in their mind,
[15:47] a transformer will be like this or this. So you have to speak differently to different audience.
[15:53] However, when we are giving a speech, there is a situation very difficult to handle. It is that
[15:59] our audience's backgrounds are very different. You will be in trouble. When will we encounter
[16:04] this kind of situation, I think job talk will probably be one of it. Why? Consider that you
[16:10] are applying for a faculty position. Then you will be asked to give a speech in front of a row of
[16:16] professors. They want to listen to what kind of research you have done. But you know, those committee
[16:22] members may not be your peers. However, inside committee member, someone can make the final
[16:28] decision. For example, the head of department. That guy may not have any ML background. Assume
[16:35] that your talk is very professional. Go deeply. The guy probably didn't understand at all and
[16:41] then becomes drowsy and didn't hear what you were talking about. When the committee discussed after
[16:46] the presentation, some people may ask. Assume that as head of department. When others ask,
[16:53] what do you think of the performance of the candidate who just presented?
[16:57] The influential guy just woke up and had no idea how to give any comment.
[17:02] Then you can't have any support from the one who can make a decision.
[17:06] That fact that you need to know is that
[17:08] people not in your field are much more than people in the same field.
[17:13] Because people in the same field as you are way less than people in different fields.
[17:18] In fact, most of the committee member are not in the same field as you.
[17:22] The majority of the committee may not have the same background as you.
[17:26] When the content in your talk is very advanced,
[17:29] then there is no way you can get the support of the majority.
[17:32] But on the other hand, suppose you
[17:35] made it very plain, just talk about some basic content.
[17:39] There are still some people in the committee who have a similar background as you.
[17:43] They might not get how special you are.
[17:45] So how to deal with it?
[17:47] You have to make your talk, highbrows and lowbrows alike can enjoy.
[17:50] the insider knows the ropes, while the outsider just comes along for the ride.
[17:56] Then how to achieve this goal? It is not easy. I could even say it is art level.
[18:01] But there is a simple trick you can consider. When you are arranging the talk, you can begin
[18:08] with some basic content that most people can understand. After that, you can go to the advanced
[18:13] content. Although some audience may not follow. When you come into advanced content, at least,
[18:19] from the beginning part, they know what is it about, what kind of research you have done.
[18:25] After you finish the advanced part of your speech, you can have a summary to highlight what your
[18:30] contributions are. Your audience might miss the advanced part, but at least when they wake up
[18:41] at the summary part, they will more or less know what it is all about.
[18:46] How to let people of different backgrounds can understand are things that you need to learn and
[18:51] think. To another part I would like to share is about time management. Time decide what we can
[18:57] talk about. Assume that you are preparing a job talk. You have five papers to talk about. For each
[19:04] paper to give a clear presentation. You may need 15 minutes. You want to completely introduce all
[19:12] your research. You need at least 75 minutes. But now you only have 45 minutes. Don't think that
[19:19] They give me 45 minutes. If I speak more than that, the audience may be happy about that.
[19:25] It is not possible. Committee members are quite busy. They may have their next meetings
[19:30] after your session, so you can't overrun. You have to finish in 45 minutes.
[19:36] However, based on your estimation each study takes 15 minutes. You at least need to spend 75 minutes
[19:43] to finish your talk. But you only have 45 minutes. What would you do? Here may have two
[19:50] possible options. Option A is shorted the presentation time of each research from 15
[19:56] minutes to 9 minutes. You can still introduce all of your studies, and it takes only 45 minutes.
[20:03] In option B, you decide to introduce only three of them and skip two of your work.
[20:08] You can also finish in 45 minutes. Which one will you choose? Which one is better?
[20:16] What will be your choice? Option A or Option B?
[20:20] There is no standard answer. But I can give a psychological experiment for your reference.
[20:26] This experiment comes from this book named Thinking Fast and Slow. The experiment is from
[20:32] a paper in 1998. The title mentioned that less is better. How do they prove that? Here are some
[20:39] of the experiments. Assume that there are two sets of products. They both have 8 dinner plates,
[20:46] 8 bowl, and 8 dessert plates. They are in good condition. Group A and Group B both have the same
[20:58] content. But there also comes with some extra products in Set A. It has 8 cups, but 2 of them
[21:05] are broken. And 7 saucers. Out of 8 are broken too. So, what do you think? Which set of product?
[21:12] set A or set B
[21:14] will have a higher value.
[21:17] A rational idea is make a comparison
[21:19] between set A and set B.
[21:21] They include the same content but
[21:23] but set A has some extra cups
[21:25] with saucers. Although some of them
[21:27] are broken, set A should be more
[21:29] valuable than B.
[21:30] Let's see what the experimental result is.
[21:35] Suppose we only show
[21:37] set B product to the testers.
[21:38] They are willing to pay $33
[21:40] on average
[21:41] to buy set B.
[21:43] Instead, if we only show set A to the testers, they are only willing to pay $23 on average
[21:50] to buy set A. So when people compare set A and set B separately, the values of two sets are
[21:56] the other way around. Even though set A has extra cups and saucers than B, but people will think
[22:02] that set B's value is more than set A's. Why is this? Because the testers think there are some
[22:08] flaws in these products. When they saw something flawed, it will lower down its value. Although a
[22:14] lot of other things are pretty well, but once people see something flawed, they often reduce
[22:20] the value of it. You might want to say how is that experiment related to a talk?
[22:25] Let us replace those five products with your five publications.
[22:29] Then assume that publications 1, 2, 3 are very original and
[22:34] Publications 4 and 5 is not that good.
[22:37] They are incremental.
[22:39] Suppose use this set in your presentation.
[22:42] Compare to this set for presentation.
[22:44] Set B presentation may obtain a higher evaluation.
[22:48] So, less is more.
[22:50] Less is more the more things the better.
[22:52] Presenting more is not always better.
[22:55] Instead of talking about a lot of different things,
[22:58] and some of the content is not so exciting,
[23:01] it's better to present the most exciting content.
[23:04] The above are some tips about what to present.
[23:12] Next, we will go to how to present.
[23:14] Because of the limited time,
[23:16] I just select a few tips that are easiest to operate.
[23:19] There are lots of tips to give a good talk.
[23:22] Here we just talk about some of them.
[23:24] The tips come from a characteristic of the audience.
[23:27] The audience is very easy to lose attention.
[23:31] Assuming this is what you say,
[23:33] you thought your audience can take them all.
[23:35] Actually, it's not.
[23:37] Your audience
[23:37] Only listen to part of your speech. There are many parts that they might not concentrate.
[23:43] Maybe at that moment, the audience suddenly distracted by replying to an email.
[23:48] Didn't hear what you said. Maybe in that place, he's suddenly thinking about what to eat for
[23:53] dinner. Miss another part of your speech. The audience is very easily distracted.
[24:00] So the tips we are going to talk about is to help you. Keep your audience more focused.
[24:05] Or at least, avoid your audience from being distracted.
[24:09] Alright, the first tip is not to copy and paste the entire paragraph into your slides.
[24:14] I find that some people may just
[24:16] completely copy the whole paragraph from a paper.
[24:20] Place it directly inside the slide.
[24:23] This is a bad idea for a presentation.
[24:25] Because when you give the audience an entire block of text,
[24:28] it is difficult for them to understand.
[24:31] It takes time to read a long paragraph.
[24:33] in order to be able to understand the content of this text.
[24:37] As the audience distracted by the long paragraph,
[24:40] he could not hear what you are talking.
[24:42] The whole paragraph can be very distracted.
[24:45] My suggestion is that when you're working on your slides,
[24:48] each bullet better be up to two lines.
[24:51] The next suggestion is that
[24:52] sometimes we need to explain a very complex thing
[24:56] or a very complex model.
[24:58] For example, you want to explain what LSTM is.
[25:02] If you begin with, the complete structure of LSTM on a slide, your audience will probably be very confused, because they saw so many blocks and lines.
[25:12] They don't know where to start. What should you do?
[25:16] A tip you can use, at this situation, is to make the best use of animation.
[25:21] Make the best use of your PowerPoint animation.
[25:24] How?
[25:24] If I explain LSTM, I would probably start, with a memory block, and we have an input X.
[25:32] that input will be transformed into Z.
[25:34] This input would determine three gates
[25:37] from three different transforms
[25:39] resulting in Forget-Gate,
[25:41] Input-Gate and Output-Gate.
[25:43] Input-Gate will multiply
[25:45] element-wise with Z.
[25:47] Forget-Gate will multiply
[25:49] element-wise with the memory block.
[25:52] And then we
[25:53] will take the information
[25:55] of Input-Gate
[25:56] and memory block,
[25:57] add them together,
[25:58] and then
[25:59] the added result
[26:00] will be the next time step's
[26:03] memory block.
[26:04] We would also use
[26:05] that added results perform element-wise multiplication
[26:09] with the output gate to get the LSTM output at time step t.
[26:13] And then we will repeat the same operation
[26:16] the next time step input x underscore t1 has the same linear transforms
[26:21] to obtain z with 3 gate.
[26:24] And then,
[26:25] with the same element-wise multiplication
[26:27] with z and
[26:29] input gate,
[26:30] and then element y's multiply for get gate and memory.
[26:33] Sum the result
[26:34] to get the next time step memory.
[26:37] Then do the same element y's multiplication with output gate.
[26:41] To get the y at the t plus 1 time step,
[26:43] the output
[26:44] here
[26:45] will be the next time step input sometimes.
[26:48] Also the memory
[26:49] can be the next time step input too.
[26:52] If you explain the components one by one,
[26:54] it would be easier to introduce complex concepts,
[26:58] easier to understand.
[26:59] So make good use of PowerPoint animations
[27:02] can help you better explain complex things.
[27:06] The next tip is,
[27:07] when you introduce your work,
[27:09] it is likely that you
[27:11] will mention some of the tables.
[27:13] I found that when some students explain a table like this,
[27:16] here I have a table,
[27:18] it shows that our proposed method is better than the baseline.
[27:22] And that's all.
[27:23] The problem is,
[27:24] when there is a complex table
[27:26] for the audience,
[27:27] it is difficult for them
[27:29] to get what your baseline is
[27:31] and where your proposed method is right away.
[27:33] So when you are talking about a table,
[27:36] my advice is
[27:37] you circle what you want to compare.
[27:39] For example,
[27:40] for this table,
[27:41] you can say that
[27:43] what we presented in this table are the values of phone error rates.
[27:47] For phone error rate, smaller is better.
[27:49] And then here is my baseline.
[27:51] And here is what I proposed.
[27:53] And then you will find out
[27:55] Comparing the baseline and our proposed approach.
[27:58] The phone error rate of the proposed approach is much lower.
[28:04] You specific highlight what you want to compare
[28:06] so that the audience is easier to know what you want to compare in a table.
[28:10] Your slides may include some figures to present your experimental results.
[28:15] I found that some students do not introduce
[28:17] their horizontal axis and vertical axis
[28:20] and what the legends mean.
[28:22] If you do not explain the horizontal axis,
[28:25] the vertical axis and chart legend. Your audience will have to bother to guess or read the text on
[28:32] the figure to understand what they are. That will let your audience be distracted. That will let your
[28:37] audience be distracted. So when you talk about a figure, it is better to do it in this way. Here,
[28:43] the horizontal axis is training epic. The vertical axis is the total reward. Here the vertical axis
[28:50] is the total reward.
[28:51] The reward is the bigger the better.
[28:54] Next, you will introduce the legends.
[28:56] You might say,
[28:57] the blue curve is the result of the linear model.
[29:00] And the orange curve is the result of using two layers of deep network.
[29:04] This gray curve
[29:06] is the result using four layers network.
[29:09] When you tell your audience like that,
[29:10] they will be more clear what is this figure about.
[29:14] After the introduction,
[29:15] it's not over yet.
[29:16] Next,
[29:17] you would like to tell your audience what this figure concludes?
[29:20] What information does this figure show us?
[29:22] The same idea is also applicable to the tables.
[29:25] After you show a table to the audience,
[29:28] you also need to talk about what do we learn from the table.
[29:31] In this example, I might say,
[29:34] we find this four-layer model
[29:37] can get the highest reward.
[29:38] But the two-layer model converges faster than the four-layer model.
[29:43] If you specify what is learned from a figure or table,
[29:46] Even though your audience was distracted during your introduction to the figure,
[29:50] it doesn't matter. At least with the conclusion being specified, they still know what can be
[29:55] learned from a figure or table. Because of the time limit, we may need to stop it here.
[30:02] I think how to give a good talk or a good lecture is an art. We only have half hour today.
[30:09] It's unlikely we can go through all the tips, but you can just remember the basic principle.
[30:15] Put yourself in your audience's shoes. Put it into your heart. Think as your audience. As long
[30:21] as you remember this principle. I believe you will keep getting progress. Let us work together.
[30:27] Today's speech ends here. Thank you very much. Thank you.
