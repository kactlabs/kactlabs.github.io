Title: How We Helped a 15 Year Old Indian Girl from Dubai Invent a Browser for SpaceAI
Date: 2026-12-26
Category: SpaceAI
Tags: Kactii, Kacto, SpaceAI, SpaceTech, Browser, Student Innovation, Kactii Academy
Slug: how-we-helped-15-year-old-indian-girl-to-invent-a-new-browser
Status: Published
Cover: image/2026-12-26-how-we-helped-15-year-old-indian-girl-to-invent-a-new-browser/1798295401614-opt.jpg

![1798295401614](image/2026-12-26-how-we-helped-15-year-old-indian-girl-to-invent-a-new-browser/1798295401614-opt.jpg)

Most weekend classes end with homework. This one ended with a browser.

Dhriti Attavar, an Indian girl from Dubai, recently joined our weekend classes at Kactii. We gave her a task that was short, open and a little unfair: invent something.

We did not hand over a list of topics or a sample project to copy. She had to find a problem worth solving and bring us an idea.

She came back with a question about a tool we all use every day and rarely think about. Why is there no browser made for people who work with space data?

That question became Kacto Browser, a better browser for Space and SpaceAI. The idea was Dhriti's. Our part was to help her improve it, and to turn it into something that runs.

## The Problem She Noticed

Existing browsers are great. They are fast, stable and good at what they were designed for: web pages, video, email, shopping and documents.

Space work is different. A student who downloads a satellite image soon learns that the browser that found the file often cannot show it properly. The file lands in the downloads folder, and the search for another tool begins.

Dhriti's idea starts at that gap. Here is what gets in the way.

**Space files are not normal images**
A GeoTIFF looks like a picture file, but it also carries location information that ties each pixel to a place on Earth. Mainstream browsers are not built to open one as a map.

**Radar data needs special handling**
SAR, or Synthetic Aperture Radar, makes images using radio waves instead of sunlight. The raw values usually need scaling before a human eye can make sense of them.

**The work is spread across too many tools**
A learner may search in a browser, view the file in a desktop program, process it in Python and ask an AI chatbot for help. Every switch costs time, and beginners often give up at one of them.

**General AI assistants do not see the data**
A chatbot in a side panel can explain what SAR means. That is not the same as helping with the actual scene open on your screen.

None of this means that today's browsers are bad. They serve billions of people, and space data is a small corner of what those people need. But for anyone in that corner, the gap is there every single day.

## What SpaceAI Means

SpaceAI is the term we use at Kactii for AI applied to space. The idea is simple, even when the technology is not.

Satellites collect far more data than people can look at by hand. AI can help sort it, compare it and point to the parts that deserve attention.

**Earth observation**
Satellite images can show floods, crop health, forest loss and city growth. AI helps find the changes between one image and the next.

**Radar analysis**
SAR can see through cloud and works at night, which makes it valuable during storms and disasters. It is also hard to read, so good tools matter even more.

**Orbits and missions**
Space is not only about pictures. Tracking satellites and planning trajectories also produce data that students and engineers need to explore.

Think of it like this. If a satellite is a camera in the sky, SpaceAI is the helper who goes through all the photos and says, "Look at this one first." Kacto is meant to be the desk where you and that helper sit together.

## From Idea to Kacto

A first idea is rarely a finished product. Dhriti brought the direction, and we worked with her to make it sharper.

The useful questions at this stage are plain ones. Who is it for? What can it do that an existing browser cannot? What should work first, and what can wait?

Those questions matter because "a new browser" sounds impossible at first. Browser engines are among the largest pieces of software in the world, and nobody should write one from scratch for a class task.

The answer is to build on what already exists. Kacto uses Chromium and Electron, so the hard work of displaying web pages is already done. That leaves the effort free for the part that makes Kacto different: space data and AI.

There is a good lesson in this for every student. Inventing does not mean making every piece yourself. It means seeing what is missing, and then adding it.

## What Kacto Can Do Today

Kacto is already working. It is an early product, but it has moved past slides and sketches.

**Opens SpaceTech files**
Kacto renders most of the common SpaceTech files we work with, including GeoTIFF and SAR data. You can look at the data in the same place where you found it.

**Runs with local AI**
Kacto supports Ollama, llama.cpp and Magnitude for its AI features. With a model running on your own computer, you can ask questions without depending on a paid cloud service.

**Blocks ads**
Kacto blocks ads as you browse. Research pages stay cleaner, and there is less to distract you from the work.

**Works as a normal browser**
Because it is built on Chromium, Kacto handles everyday websites too. A space student still needs to read papers, watch lectures and check email.

The local AI support deserves a special mention. Many students cannot pay for several AI subscriptions, and many small teams do not want to send their files to someone else's server. A browser that works with local models gives both groups a practical option.

## A Simple Example

Imagine a student who wants to study flooding near a coastal city.

In the usual way of working, she searches for satellite data, downloads a large file and finds that her browser will not display it. She installs a mapping program, learns its menus and finally sees the image. Then she opens a chatbot in another window and tries to describe what is on her screen.

With Kacto, the goal is to shorten that path. She finds the file, opens it in the browser and has an AI model available in the same window.

She still has to think, check and learn. AI can misread an image, and radar images are easy to misunderstand. But she spends her time on the flood instead of on the software.

## What Comes Next

Kacto has a long road ahead, and we want to be clear about what is planned and what is finished. The following are directions we are working towards, not features to expect today.

**A more agentic browser**
We want Kacto to carry out steps for the user, such as opening pages and collecting information from them. Important actions should always wait for the user's approval.

**MCP support**
MCP, the Model Context Protocol, is a standard way to connect AI models with outside tools and data. Supporting it would let Kacto work with many other systems without a custom connection for each one.

**Deeper SpaceTech features**
Showing a file is only the first step. We want to make it easier to search for satellite scenes, compare them and understand what has changed.

Security will grow in importance with each of these. The more a browser can do on your behalf, the more carefully it must be built.

## Why This Story Matters to Us

It would be easy to tell this as a story about software. For us, it is mostly a story about how people learn.

**Open tasks bring out real ideas**
When every student gets the same project, every student produces the same answer. "Invent something" is harder, but it leaves room for an idea that the teacher did not expect.

**Beginners see what experts have accepted**
People who have used the same tools for years stop noticing the inconvenience. A newcomer asks why it has to be this way, and sometimes there is no good reason.

**Location is not a barrier**
Dhriti is from Dubai, and Kactii works with people across several countries. A weekend class and an internet connection were enough to begin.

**Support turns ideas into products**
Many students have good ideas that never leave a notebook. What they often lack is someone who takes the idea seriously and helps with the next step.

This is what we want Kactii Academy to be. Our mission is E4E, Education 4 Everyone, and our focus is on GenAI, DeepTech, SpaceTech and Robotics. Kacto touches several of those at once, and it began with one student and one task.

![Kacto new tab page with a search box and a grid of AI news cards](image/2026-12-26-how-we-helped-15-year-old-indian-girl-to-invent-a-new-browser/1798295952922-opt.jpg)

*The Kacto new tab page. A single search box sits on top, powered by Brave Search, with a grid of AI news cards below it.*

![Kacto AI side panel summarizing a news article next to the web page](image/2026-12-26-how-we-helped-15-year-old-indian-girl-to-invent-a-new-browser/1798296003474-opt.jpg)

*The Kacto AI side panel next to an open article. It summarizes the page, then answers a follow-up request for a better title, and the model is chosen at the bottom of the panel.*

## Your Turn

If you are a student reading this, try the same task this weekend. Pick a tool you use every day. Ask who it does not serve well. Then write down what you would change.

You do not need a perfect plan, a big team or permission. Dhriti started with a gap she noticed and the courage to call it an idea.

Congratulations, Dhriti. We are proud to have helped, and we are excited to see what you invent next.

Connect with Dhriti on LinkedIn:
[https://www.linkedin.com/in/dhriti-attavar/](https://www.linkedin.com/in/dhriti-attavar/)

Learn more about our classes:
[https://academy.kactii.com](https://academy.kactii.com)