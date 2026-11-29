Title: Cutting Through the Static: Which Filter Gives Us the Clearest Radar View of Earth?
Date: 2026-12-01
Category: SpaceAI
Tags: SAR, Speckle Noise, Remote Sensing, Satellite Imagery, Earth Observation, Image Processing
Slug: speckle-noise-analysis-sar-space-data
Status: Published
Cover: image/2026-12-01-speckle-noise-analysis-sar-space-data/1795976523828-opt.jpg

![1795976523828](image/2026-12-01-speckle-noise-analysis-sar-space-data/1795976523828-opt.jpg)

Every day, radar satellites circle the planet and capture it through clouds, smoke and complete darkness. Synthetic Aperture Radar (SAR) doesn't care whether it's noon in Manila or midnight over the Arctic. It sends down its own microwave pulses and listens for the echo, which makes it one of the most reliable eyes humanity has in orbit.

There's a catch, though, and anyone who has opened a raw SAR image knows it. The picture looks like it was taken through a sandstorm. That grainy texture is called speckle, and it's one of the biggest obstacles between raw radar data and useful insight.

Our team set out to answer a practical question: which filter actually cleans up speckle best, and what do you give up when you choose one over another?

The research paper, "Speckle Noise Analysis for Synthetic Aperture Radar (SAR) Space Data," by Sanjjushri Varshini R, Rohith Mahadevan, Mathivanan Periasamy, Raja CSP Raman and Lokesh M., is available on arXiv (2408.08774).

## Why Speckle Matters

Speckle isn't a sensor defect. It's physics. When a radar pulse hits the ground, thousands of tiny reflections from rocks, leaves, waves and rooftops bounce back at slightly different times. They interfere with each other, some strengthening the signal and some cancelling it out. The result is a salt-and-pepper pattern laid over the real scene.

For a disaster team mapping a flood, a farmer checking crop health, or a geologist tracing a fault line, that noise is expensive. It hides edges, blurs boundaries and confuses the AI models that increasingly do the first pass of analysis. Filter too hard and you erase the details you needed. Filter too little and the noise stays. That trade-off is the whole game.

## What We Tested

We started with real SAR data from the Alaska Satellite Facility, one of the world's leading public archives of radar imagery. Raw NetCDF files were converted to images using tools like GDAL, keeping spatial and radiometric integrity intact, and every image was stored with its metadata so results could be traced back to the source.

The study covers six widely used speckle filters, including the adaptive Frost filter. The head-to-head scorecard below focuses on the five with complete results:

**Lee Filter**
An adaptive classic. It uses local statistics to smooth flat areas firmly while easing off near edges.

**Kuan Filter**
Built on a multiplicative noise model, which matches how speckle actually behaves in radar data.

**Gaussian Filter**
Simple linear smoothing. Fast and familiar, but blind to edges.

**Median Filter**
A non-linear filter that replaces each pixel with its neighbourhood median, good at knocking out outliers.

**Bilateral Filter**
Weighs both spatial closeness and intensity similarity, smoothing within regions while trying to respect boundaries.

## How We Scored Them

No single number tells the full story, so every filter was judged on five metrics:

**PSNR (Peak Signal-to-Noise Ratio)**
Higher is better. It measures how much true signal survives compared with the noise left behind.

**MSE (Mean Squared Error)**
Lower is better. It's the average pixel-level difference from the reference image.

**SSIM (Structural Similarity Index)**
Closer to 1 is better. It checks whether shapes, textures and structure still look right.

**ENL (Equivalent Number of Looks)**
Higher generally means smoother uniform areas such as calm water or open fields.

**SSI (Speckle Suppression Index)**
Lower is better. It shows how well speckle was reduced relative to the original image.

## The Results

Two filters pulled clearly ahead of the pack.

**Lee: The Fidelity Champion**
Highest PSNR at 40.21, lowest MSE at 6.20 and the lowest SSI at 1.103. Lee keeps the most true signal with the least error.

**Kuan: The Structure Champion**
Highest SSIM at 0.987, with a strong PSNR of 37.98, MSE of 10.34 and SSI of 1.122. Kuan preserves the shape of the scene better than any other filter tested.

**Gaussian, Median and Bilateral: Left Behind**
PSNR stalled at around 29 to 30, MSE rose to between 66 and 81, and SSI climbed to between 2.8 and 4.2. Gaussian's SSIM fell to 0.659.

The gap is striking. Lee's error rate is more than ten times lower than the best of the generic filters. Gaussian did post the highest ENL at 0.872, which is a useful reminder that one flattering metric can mislead: a smooth image isn't the same as an accurate one.

## What This Means for SpaceAI

Modern Earth observation increasingly runs through AI. Models detect ships, map floods, track deforestation, spot oil spills and flag landslide risk, often within hours of a satellite pass. All of them share one weakness: they're only as good as the images they're fed.

Speckle filtering is the quiet first step that decides whether a model sees a riverbank or a blur. Choosing the right filter before training or inference can lift accuracy without changing a single line of model code. It's one of the cheapest performance gains available in a SAR pipeline.

From this study, the practical guidance is simple:

**Choose Lee When Precision Comes First**
Pixel-level accuracy matters most, such as change detection or measuring small differences between passes.

**Choose Kuan as a Balanced Default**
You need strong noise reduction while keeping shapes, coastlines and field boundaries intact.

**Avoid Generic Filters for Production SAR**
Gaussian, Median and Bilateral are fine for quick previews, but they leave too much speckle and lose too much structure for serious analysis.

## What Comes Next

This work opens several clear paths forward: publishing complete Frost results alongside the others, adding edge-preservation metrics, testing across more scenes and terrain types, and benchmarking classic filters against deep-learning despeckling models. Each step moves SAR processing closer to a dependable, reproducible standard that the wider SpaceAI community can build on.

Radar gives us a view of Earth that never sleeps and never clouds over. Clearing away the static is how we make that view count.

Read the full paper on arXiv: https://arxiv.org/abs/2408.08774


