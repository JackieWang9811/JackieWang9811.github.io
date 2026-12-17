---
permalink: /
title: ""
excerpt: "About me"
author_profile: true
lang: en
redirect_from: 
  - /about/
  - /about.html
---

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<span id="about-me" class="anchor-target"></span>
<nav class="language-switch" aria-label="Language switch">
  <span>English</span>
  <a href="/zh/">中文</a>
</nav>

Hi! I'm **Jiaqi Wang**. You can call me Jackie, which sounds like Jiaqi. I'm a last-year Ph.D. student in Computer Science and Technology jointly affiliated with the [Harbin Institute of Technology (Shenzhen)](https://www.hitsz.edu.cn/) (HITSZ) and the [Pengcheng Laboratory](https://www.pcl.ac.cn/) (PCL), advised by Prof. [Zhiguo Zhang](https://scholar.google.com/citations?hl=en&user=DAtNH6EAAAAJ&view_op=list_works&sortby=pubdate) and Prof. [Zhengyu Ma](https://scholar.google.com/citations?hl=en&user=21SR930AAAAJ&view_op=list_works&sortby=pubdate).

My research focuses on brain-inspired intelligence, especially on-device, lightweight, and low-power neural models such as spiking neural networks, and their applications in temporal modeling, including language cognition, auditory cognition, and neural/speech signal decoding. More recently, my internship at ByteDance has extended my work to sequence modeling for large-scale recommendation systems. Representative projects include [CET-MAE](https://github.com/JackieWang9811/CET-MAE), [S<sup>2</sup>M-Former](https://github.com/JackieWang9811/S2M-Former), [SpikeSCR](https://github.com/JackieWang9811/SpikeSCR), and [SpikCommander](https://github.com/JackieWang9811/SCommander). I also initiated [Awesome Spiking Neural Networks](https://github.com/TheBrainLab/Awesome-Spiking-Neural-Networks) (<span data-github-stars="TheBrainLab/Awesome-Spiking-Neural-Networks">{{ site.data.profile_metrics.project_stars["TheBrainLab/Awesome-Spiking-Neural-Networks"] }}</span> stars) and serve as its second contributor.

I have co-authored 13 published or accepted papers, including 5 as first author. About 10 more manuscripts are under review.

I received my M.Eng. degree in Control Science and Engineering from [Jilin University](https://www.jlu.edu.cn/) (JLU), where I worked with Prof. [Wanzhong Chen](https://dce.jlu.edu.cn/info/1182/9723.htm). I obtained my B.Eng. degree in Automation from [Northeast Electric Power University](http://www.neepu.edu.cn/) (NEEPU) under the supervision of Associate Prof. Xueqiang Shen.

{% assign metrics = site.data.profile_metrics %}
[Google Scholar](https://scholar.google.com.hk/citations?hl=zh-CN&tzom=-480&user=jz4IkO0AAAAJ){% if metrics.google_scholar_citations %} (<span data-profile-metric="google_scholar_citations">{{ metrics.google_scholar_citations }}</span> citations){% endif %} /
[GitHub](https://github.com/JackieWang9811){% if metrics.github_stars %} (<span data-profile-metric="github_stars">{{ metrics.github_stars }}</span> stars){% endif %} /
[CSDN](https://blog.csdn.net/jq_98){% if metrics.csdn_views %} (<span data-profile-metric="csdn_views">{{ metrics.csdn_views }}</span> views){% endif %} / [CV](../assets/Jiaqi_Wang_CV.pdf)

<script defer src="/assets/js/profile-metrics.js?v={{ site.time | date: '%s' }}"></script>

**Email**: mhwjq1998@gmail.com; **WeChat**: JackieWang9811. Please feel free to email me. 😊

---

### 🔍 Research Interests

My research mainly focuses on:
- **Brain-inspired Computing**, with a focus on **Spiking Neural Networks (SNN)**
- **Temporal & Sequential Modeling**, especially for cognition-inspired and recommendation scenarios
- **Efficient Speech and Language Models for Edge AI**, targeting lightweight, low-power, and high-performance networks
- **Neural/Speech Signal Decoding**, including EEG, ECG, EMG, and auditory attention/cognition

<section class="collaboration" aria-labelledby="-call-for-collaboration">
  <div class="collaboration__header">
    <h3 id="-call-for-collaboration">🤝 Call for Collaboration</h3>
    <a href="mailto:{{ site.author.email }}"><i class="fas fa-envelope" aria-hidden="true"></i> Email me</a>
  </div>
  <p>Can SNNs cut latency and energy use in on-device speech and language models without sacrificing accuracy?</p>
  <p>I'd like to compare spiking and conventional models on the same hardware. I also welcome collaborations on BCI decoding and sequence modeling for recommender systems.</p>
</section>

## 🌟 Featured Projects
{: #featured-projects .section-title }

<div class="project-grid">
  <article class="project-card">
    <div class="project-card__top">
      <span class="project-card__venue">AAAI 2026</span>
      <span class="project-card__stars">★ <span data-github-stars="JackieWang9811/SCommander">{{ site.data.profile_metrics.project_stars["JackieWang9811/SCommander"] }}</span></span>
    </div>
    <h3>SpikCommander</h3>
    <p>High-performance spiking Transformer for efficient speech command recognition.</p>
    <div class="project-card__tags">
      <span>SNN</span><span>Speech</span><span>Transformer</span>
    </div>
    <div class="project-card__links">
      <a href="https://arxiv.org/abs/2511.07883v1">Paper</a>
      <a href="https://github.com/JackieWang9811/SCommander">Code</a>
    </div>
  </article>

  <article class="project-card">
    <div class="project-card__top">
      <span class="project-card__venue">NeurIPS 2025</span>
      <span class="project-card__stars">★ <span data-github-stars="JackieWang9811/S2M-Former">{{ site.data.profile_metrics.project_stars["JackieWang9811/S2M-Former"] }}</span></span>
    </div>
    <h3>S<sup>2</sup>M-Former</h3>
    <p>Spiking symmetric mixing Branchformer for brain auditory attention detection.</p>
    <div class="project-card__tags">
      <span>EEG</span><span>BCI</span><span>Attention</span>
    </div>
    <div class="project-card__links">
      <a href="https://arxiv.org/abs/2508.05164">Paper</a>
      <a href="https://github.com/JackieWang9811/S2M-Former">Code</a>
    </div>
  </article>

  <article class="project-card">
    <div class="project-card__top">
      <span class="project-card__venue">Neural Networks</span>
      <span class="project-card__stars">★ <span data-github-stars="JackieWang9811/SpikeSCR">{{ site.data.profile_metrics.project_stars["JackieWang9811/SpikeSCR"] }}</span></span>
    </div>
    <h3>SpikeSCR</h3>
    <p>Efficient speech command recognition with spiking neural networks and curriculum distillation.</p>
    <div class="project-card__tags">
      <span>SNN</span><span>Distillation</span><span>Efficient AI</span>
    </div>
    <div class="project-card__links">
      <a href="https://arxiv.org/abs/2412.12858">Paper</a>
      <a href="https://github.com/JackieWang9811/SpikeSCR">Code</a>
    </div>
  </article>

  <article class="project-card">
    <div class="project-card__top">
      <span class="project-card__venue">ACL 2024</span>
      <span class="project-card__stars">★ <span data-github-stars="JackieWang9811/CET-MAE">{{ site.data.profile_metrics.project_stars["JackieWang9811/CET-MAE"] }}</span></span>
    </div>
    <h3>CET-MAE</h3>
    <p>Contrastive EEG-text masked autoencoder for transferable EEG-to-text decoding representations.</p>
    <div class="project-card__tags">
      <span>EEG-to-Text</span><span>MAE</span><span>Representation</span>
    </div>
    <div class="project-card__links">
      <a href="https://arxiv.org/abs/2402.17433">Paper</a>
      <a href="https://github.com/JackieWang9811/CET-MAE">Code</a>
    </div>
  </article>
</div>

## 📝 Publications 
{: #publications .section-title }

{% include publications.html %}

## 🎓 Education
{: #education .section-title }

<div class="edu-container">

  <!-- PhD -->
  <div class="edu-item">
    <div class="edu-left">
      <img src="../images/logo_hitsz.png" class="edu-logo">
      <img src="../images/logo_pcl.png" class="edu-logo">
    </div>
    <div class="edu-text">
      <strong>Harbin Institute of Technology, Shenzhen (HITSZ) & Pengcheng Laboratory (PCL)</strong>  
      <br> Ph.D. in Computer Science and Technology (Joint Program)  
      <br> 2023 – Present
    </div>
  </div>

  <!-- Master -->
  <div class="edu-item">
    <div class="edu-left">
      <img src="../images/logo_jlu.png" class="edu-logo">
    </div>
    <div class="edu-text">
      <strong>Jilin University (JLU)</strong>  
      <br> M.Eng. in Control Science and Engineering  
      <br> 2020 – 2023
    </div>
  </div>

  <!-- Bachelor -->
  <div class="edu-item">
    <div class="edu-left">
      <img src="../images/logo_neepu.png" class="edu-logo">
    </div>
    <div class="edu-text">
      <strong>Northeast Electric Power University (NEEPU)</strong>  
      <br> B.Eng. in Automation  
      <br> 2016 – 2020
    </div>
  </div>

</div>

## 📚 Academic Service
{: #academic-service .section-title }

I have experience in reviewing for high-impact AI conferences and journals, including:

**Conferences:** AAAI 2027; NeurIPS 2026; AAAI 2026; ACL ARR 2026/25 (whole year); ICLR 2026/25; ICME 2026/25; ACM MM 2026/24; ICASSP 2026/23.<br>
**Journals:** IEEE TCSVT; Neurocomputing; Neuromorphic Computing and Engineering; IEEE TNSRE; IEEE TIM; Biomedical Signal Processing and Control, et al.

## 🔭 Open Source Projects
{: #open-source-projects .section-title }

🧠 [Awesome Spiking Neural Networks](https://github.com/TheBrainLab/Awesome-Spiking-Neural-Networks) (<span data-github-stars="TheBrainLab/Awesome-Spiking-Neural-Networks">{{ site.data.profile_metrics.project_stars["TheBrainLab/Awesome-Spiking-Neural-Networks"] }}</span> stars)<br>
[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/TheBrainLab/Awesome-Spiking-Neural-Networks)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

I initiated and maintain this curated SNN paper/code/resource list as the project's second contributor. PRs for missing SNN papers are welcome.


## 🏢 Work Experience
{: #work-experience .section-title }

- Intern, **ByteDance**, focusing on sequence modeling for large-scale recommendation systems
- Jun 2022 – Aug 2022, AI Engineer Intern, **Huawei ICT (Optic Line)**, 3D Computer Vision & FTTR


## ⭐ Awards
{: #awards .section-title }

- 2026 Invited participant, **Xiaomi "Top Talent" Project Group Shenzhen Technical Salon**
- 2026 Invited participant, **Xiaohongshu REDstar Top Talent Program Technical Salon**
- 2026 Invited participant, **Taobao/Taotian Star Program**
- 2023 **Qianxin Social Scholarship** – **only four awardees in Jilin University**
- 2023 **Excellent Master Graduate of Jilin University** – Top 6%
- 2022 **National Scholarship for Postgraduates** – Top 6%
- 2022 2nd Prize of Jilin University Excellent Postgraduate 
- 2021 2nd Prize of Jilin University Excellent Postgraduate
- 2021 **Excellent Postgraduate of Jilin University** – Top 4%
- 2021 3rd Prize of "Huawei Cup" The 18th China Post-Graduate Mathematical Contest in Modeling 
- 2021 Postgraduate Scholarship of Jilin University 
- 2020 Postgraduate Scholarship of Jilin University
- 2020 Outstanding Graduate of NEEPU
- 2019 First-class Scholarship for Outstanding Students of NEEPU
- 2019 Outstanding Student of NEEPU

These academic and industry experiences keep me close to both frontier research and real-world AI innovation.


## 📸 Highlights
{: #highlights .section-title }

Here are some moments and highlights of my journey:

<div class="gallery">
  <img src="../images/techopenday-2026.jpg" alt="TechOPENDAY highlight" class="gallery-image">
  <img src="../images/redstar-2026.jpg" alt="REDstar technical salon highlight" class="gallery-image">
  <img src="../images/AAAI2026_1.png" alt="Image 6" class="gallery-image">
  <img src="../images/AAAI2026_2.png" alt="Image 6" class="gallery-image">
  <img src="../images/Nips-poster.png" alt="Image 5" class="gallery-image">
  <img src="../images/page1.jpg" alt="Image 1" class="gallery-image">
  <img src="../images/page2.jpg" alt="Image 2" class="gallery-image">
  <img src="../images/page3.jpg" alt="Image 3" class="gallery-image">
  <img src="../images/page4.jpg" alt="Image 4" class="gallery-image">
</div>


<style>
/* 整体正文字体风格：优先使用 Inter，其次系统字体 */
body, .page__content {
  font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
               "Helvetica Neue", Arial, sans-serif;
  font-size: 17px;
  line-height: 1.7;
}

/* 二级标题样式：左侧 emoji，右侧浅灰分隔线 */
.section-title {
  font-size: 20px;
  font-weight: 600;
  margin-top: 32px;
  margin-bottom: 10px;

  display: flex;
  align-items: center;
}

/* 右边那条分隔横线 */
.section-title::after {
  content: "";
  flex: 1;
  margin-left: 12px;
  border-bottom: 1px solid #e6e6e6;
}

/* 第一块标题不要太大的上边距 */
.page__content > .section-title:first-of-type {
  margin-top: 10px;
}

/* 列表稍微紧凑一点 */
.page__content ul {
  margin-top: 4px;
  margin-bottom: 8px;
}

/* Education 布局 */
.edu-container {
  display: flex;
  flex-direction: column;
  gap: 18px;
  margin-top: 10px;
}

.edu-item {
  display: flex;
  align-items: center;
  gap: 16px;
}

.edu-left {
  width: 140px;
  display: flex;
  gap: 10px;
  justify-content: flex-start;
}

.edu-logo {
  width: 55px;
  height: 55px;
  object-fit: contain;
}

.edu-text {
  font-size: 17px;
  line-height: 1.4;
}

.project-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin: 12px 0 26px;
}

.project-card {
  border: 1px solid #e6e9ef;
  border-radius: 8px;
  padding: 14px 15px;
  background: #ffffff;
  box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
}

.project-card__top,
.project-card__links,
.project-card__tags {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.project-card__top {
  justify-content: space-between;
  margin-bottom: 8px;
}

.project-card h3 {
  margin: 0 0 6px;
  font-size: 18px;
  line-height: 1.25;
}

.project-card p {
  min-height: 58px;
  margin: 0 0 10px;
  font-size: 14px;
  line-height: 1.45;
}

.project-card__venue,
.project-card__stars,
.project-card__tags span {
  display: inline-flex;
  align-items: center;
  min-height: 24px;
  border-radius: 6px;
  padding: 1px 8px;
  font-size: 12px;
  line-height: 1.2;
}

.project-card__venue {
  color: #ffffff;
  background: #00369F;
}

.project-card__stars {
  color: #314155;
  background: #f3f6fa;
}

.project-card__tags {
  margin-bottom: 12px;
}

.project-card__tags span {
  color: #4c5b6d;
  background: #f7f9fb;
  border: 1px solid #e7ebf0;
}

.project-card__links a {
  display: inline-flex;
  align-items: center;
  min-height: 28px;
  border: 1px solid #00369F;
  border-radius: 6px;
  padding: 2px 10px;
  color: #00369F;
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
}

.project-card__links a:hover {
  color: #ffffff;
  background: #00369F;
}

@media (max-width: 760px) {
  .project-grid {
    grid-template-columns: 1fr;
  }

  .project-card p {
    min-height: 0;
  }
}

/* Gallery 布局 */
.gallery {
  display: flex;
  overflow-x: auto;
  gap: 20px;
  padding: 10px 0;
}

.gallery-image {
  width: 200px;
  height: 200px;
  object-fit: cover;
  border-radius: 10px;
  flex-shrink: 0;
}

.language-switch {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 8px;
  margin-bottom: 18px;
  font-size: 14px;
}

.language-switch span,
.language-switch a {
  display: inline-flex;
  align-items: center;
  min-height: 30px;
  padding: 2px 10px;
  border: 1px solid #d6d6d6;
  border-radius: 6px;
  text-decoration: none;
}

.language-switch span {
  color: #ffffff;
  background: #00369F;
  border-color: #00369F;
}

.language-switch a {
  color: #00369F;
  background: #ffffff;
}

#about-me.anchor-target {
  display: block;
  height: 0;
  margin-top: 0;
  scroll-margin-top: 80px;
}
</style>
