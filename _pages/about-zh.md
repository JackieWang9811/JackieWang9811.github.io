---
permalink: /zh/
title: ""
excerpt: "关于我"
author_profile: true
lang: zh-CN
---

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<span id="about-me" class="anchor-target"></span>
<nav class="language-switch" aria-label="语言切换">
  <a href="/">English</a>
  <span>中文</span>
</nav>

你好！我是**王嘉琪**，英文名 Jackie，目前是[哈尔滨工业大学（深圳）](https://www.hitsz.edu.cn/)（HITSZ）与[鹏城实验室](https://www.pcl.ac.cn/)（PCL）联合培养的计算机科学与技术专业最后一年博士研究生，导师为[张治国教授](https://scholar.google.com/citations?hl=en&user=DAtNH6EAAAAJ&view_op=list_works&sortby=pubdate)和[马征宇教授](https://scholar.google.com/citations?hl=en&user=21SR930AAAAJ&view_op=list_works&sortby=pubdate)。

{% include phd-openings.html %}

我的研究关注类脑智能，尤其是面向端侧、轻量级、低功耗场景的神经网络模型，例如脉冲神经网络，以及它们在时序建模中的应用，包括语言认知、听觉认知和神经/语音信号解码。在字节跳动实习期间，我研究了大规模推荐系统中的序列建模问题。代表性项目包括 [CET-MAE](https://github.com/JackieWang9811/CET-MAE)、[S<sup>2</sup>M-Former](https://github.com/JackieWang9811/S2M-Former)、[SpikeSCR](https://github.com/JackieWang9811/SpikeSCR) 和 [SpikCommander](https://github.com/JackieWang9811/SCommander)。我也是 [Awesome Spiking Neural Networks](https://github.com/TheBrainLab/Awesome-Spiking-Neural-Networks)（<span data-github-stars="TheBrainLab/Awesome-Spiking-Neural-Networks">{{ site.data.profile_metrics.project_stars["TheBrainLab/Awesome-Spiking-Neural-Networks"] }}</span> stars）的发起人和第二贡献者。

{% include publication-summary.html %}

我硕士毕业于[吉林大学](https://www.jlu.edu.cn/)控制科学与工程专业，导师为[陈万忠教授](https://dce.jlu.edu.cn/info/1182/9723.htm)。本科毕业于[东北电力大学](http://www.neepu.edu.cn/)自动化专业，导师为沈学强副教授。

{% assign metrics = site.data.profile_metrics %}
[Google Scholar](https://scholar.google.com.hk/citations?hl=zh-CN&tzom=-480&user=jz4IkO0AAAAJ){% if metrics.google_scholar_citations %} (<span data-profile-metric="google_scholar_citations">{{ metrics.google_scholar_citations }}</span> 次引用){% endif %} /
[GitHub](https://github.com/JackieWang9811){% if metrics.github_stars %} (<span data-profile-metric="github_stars">{{ metrics.github_stars }}</span> stars){% endif %} /
[CSDN](https://blog.csdn.net/jq_98){% if metrics.csdn_views %} (<span data-profile-metric="csdn_views">{{ metrics.csdn_views }}</span> 访问){% endif %} / [CV](../assets/Jiaqi_Wang_CV.pdf)

<script defer src="/assets/js/profile-metrics.js?v={{ site.time | date: '%s' }}"></script>

**Email**: mhwjq1998@gmail.com; **WeChat**: JackieWang9811。欢迎通过邮件联系我。😊

---

<section class="research-band" aria-labelledby="-研究方向">
  <h3 id="-研究方向">🔍 研究方向</h3>
  <ul role="list">
    <li>
      <i class="fas fa-brain" aria-hidden="true"></i>
      <div><strong>类脑计算</strong>脉冲神经网络（SNN）</div>
    </li>
    <li>
      <i class="fas fa-stream" aria-hidden="true"></i>
      <div><strong>时序与序列建模</strong>认知启发模型与推荐系统</div>
    </li>
    <li>
      <i class="fas fa-microchip" aria-hidden="true"></i>
      <div><strong>面向端侧 AI 的模型稀疏化与推理加速</strong>降低语音与语言模型的推理延迟和能耗</div>
    </li>
    <li>
      <i class="fas fa-headphones" aria-hidden="true"></i>
      <div><strong>神经与语音信号解码</strong>EEG、ECG、EMG 信号解码及听觉注意与认知建模</div>
    </li>
  </ul>
</section>

<section class="collaboration" aria-labelledby="-合作交流">
  <div class="collaboration__header">
    <h3 id="-合作交流">🤝 合作交流</h3>
    <a href="mailto:{{ site.author.email }}"><i class="fas fa-envelope" aria-hidden="true"></i> 邮件联系</a>
  </div>
  <p>脉冲神经网络能否在保持准确率的同时，降低端侧语音和语言模型的推理延迟与能耗？</p>
  <p>欢迎一起在同一设备上对比脉冲网络与传统网络，也欢迎在脑机接口解码和推荐系统序列建模方面开展合作。</p>
</section>

## 🌟 代表项目
{: #featured-projects .section-title }

<div class="project-grid">
  <article class="project-card">
    <div class="project-card__top">
      <span class="project-card__venue">AAAI 2026</span>
      <span class="project-card__stars">★ <span data-github-stars="JackieWang9811/SCommander">{{ site.data.profile_metrics.project_stars["JackieWang9811/SCommander"] }}</span></span>
    </div>
    <h3>SpikCommander</h3>
    <p>面向高效语音命令识别的高性能脉冲 Transformer。</p>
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
    <p>用于脑听觉注意检测的脉冲对称混合 Branchformer。</p>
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
    <p>结合脉冲神经网络与课程蒸馏的高效语音命令识别方法。</p>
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
    <p>面向 EEG-to-Text 解码的对比式 EEG-文本掩码自编码预训练。</p>
    <div class="project-card__tags">
      <span>EEG-to-Text</span><span>MAE</span><span>Representation</span>
    </div>
    <div class="project-card__links">
      <a href="https://arxiv.org/abs/2402.17433">Paper</a>
      <a href="https://github.com/JackieWang9811/CET-MAE">Code</a>
    </div>
  </article>
</div>

## 📝 代表性成果
{: #publications .section-title }

{% include publications.html %}

## 🎓 教育经历
{: #education .section-title }

<ul class="profile-list education-list" aria-labelledby="education" role="list">
  <li>
    <div class="edu-logos">
      <img src="../images/logo_hitsz.png" alt="" width="48" height="48">
      <img src="../images/logo_pcl.png" alt="" width="48" height="48">
    </div>
    <div><strong>哈尔滨工业大学（深圳）与鹏城实验室</strong>计算机科学与技术博士在读（联合培养）</div>
    <span class="profile-period">2023 至今</span>
  </li>
  <li>
    <div class="edu-logos">
      <img src="../images/logo_jlu.png" alt="" width="48" height="48">
    </div>
    <div><strong>吉林大学</strong>控制科学与工程硕士</div>
    <span class="profile-period">2020 至 2023</span>
  </li>
  <li>
    <div class="edu-logos">
      <img src="../images/logo_neepu.png" alt="" width="48" height="48">
    </div>
    <div><strong>东北电力大学</strong>自动化学士</div>
    <span class="profile-period">2016 至 2020</span>
  </li>
</ul>

## 📚 学术服务
{: #academic-service .section-title }

<dl class="profile-list service-list" aria-labelledby="academic-service" lang="zh-CN">
  <div>
    <dt>会议审稿</dt>
    {% include conference-reviews.html %}
  </div>
  <div>
    <dt>部分期刊审稿</dt>
    <dd>IEEE&nbsp;TCSVT；IEEE&nbsp;TIM；IEEE&nbsp;TNSRE；Neurocomputing；Neuromorphic Computing and Engineering；Biomedical Signal Processing and Control。</dd>
  </div>
</dl>

## 🔭 开源项目
{: #open-source-projects .section-title }

{% include awesome-snn.html %}


## 🏢 工作经历
{: #work-experience .section-title }

<ol class="work-timeline" aria-labelledby="work-experience" role="list">
  <li>
    <img src="../images/logo_bytedance.png" alt="" width="40" height="40">
    <strong>字节跳动（抖音）</strong>
    <span class="profile-period">2026.05 至 2026.11</span>
    <span>实习生，研究方向为大规模推荐系统中的序列建模</span>
  </li>
  <li>
    <img src="../images/logo_huawei.svg" alt="" width="40" height="40">
    <strong>华为 ICT（Optic Line）</strong>
    <span class="profile-period">2022.06 至 2022.08</span>
    <span>AI 工程师实习生，研究方向为 3D 计算机视觉与 FTTR</span>
  </li>
</ol>


## ⭐ 奖励荣誉
{: #awards .section-title }

- 2026 受邀参加**小米“顶尖”人才项目组深圳技术沙龙**
- 2026 受邀参加**小红书 REDstar 顶尖人才计划技术沙龙**
- 2026 受邀参加**淘宝/淘天 Star 计划**
- 2023 奇安信公益奖学金，吉林大学仅 4 人获奖
- 2023 吉林大学优秀硕士毕业生，Top 6%
- 2022 研究生国家奖学金，Top 6%
- 2022 吉林大学优秀研究生二等奖
- 2021 吉林大学优秀研究生二等奖
- 2021 吉林大学优秀研究生，Top 4%
- 2021 “华为杯”第十八届中国研究生数学建模竞赛三等奖
- 2021 吉林大学研究生学业奖学金
- 2020 吉林大学研究生学业奖学金
- 2020 东北电力大学优秀毕业生
- 2019 东北电力大学优秀学生一等奖学金
- 2019 东北电力大学优秀学生

这些学术与产业经历让我持续连接前沿研究、真实场景与技术创新。


## 📸 高光时刻
{: #highlights .section-title }

这里记录了我科研旅程中的一些片段：

<div class="gallery">
  <img src="../images/techopenday-2026.jpg" alt="TechOPENDAY 高光时刻" class="gallery-image">
  <img src="../images/redstar-2026.jpg" alt="REDstar 技术沙龙高光时刻" class="gallery-image">
  <img src="../images/AAAI2026_1.png" alt="AAAI 2026 highlight 1" class="gallery-image">
  <img src="../images/AAAI2026_2.png" alt="AAAI 2026 highlight 2" class="gallery-image">
  <img src="../images/Nips-poster.png" alt="NeurIPS poster" class="gallery-image">
  <img src="../images/page1.jpg" alt="Highlight 1" class="gallery-image">
  <img src="../images/page2.jpg" alt="Highlight 2" class="gallery-image">
  <img src="../images/page3.jpg" alt="Highlight 3" class="gallery-image">
  <img src="../images/page4.jpg" alt="Highlight 4" class="gallery-image">
</div>


<style>
body, .page__content {
  font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
               "Helvetica Neue", Arial, sans-serif;
  font-size: 17px;
  line-height: 1.7;
}

.section-title {
  font-size: 20px;
  font-weight: 600;
  margin-top: 32px;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
}

.section-title::after {
  content: "";
  flex: 1;
  margin-left: 12px;
  border-bottom: 1px solid #e6e6e6;
}

.page__content > .section-title:first-of-type {
  margin-top: 10px;
}

.page__content ul {
  margin-top: 4px;
  margin-bottom: 8px;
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
