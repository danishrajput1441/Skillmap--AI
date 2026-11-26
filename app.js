/* ═══════════════════════════════════════════════════════════════════════════
   SkillMap AI — Frontend Application Logic
   Developed by: Danish Rajput | MDC Minor Degree 3rd Year
   ═══════════════════════════════════════════════════════════════════════════ */

const BASE_URL = window.location.origin.includes('http') ? window.location.origin : 'http://127.0.0.1:5000';
const API_ANALYZE = `${BASE_URL}/analyze`;
const API_COMPANY = `${BASE_URL}/analyze-company`;

// ── Navigation & Mode Switching ─────────────────────────────────────────────
function show(id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  const el = document.getElementById(id);
  if (el) el.classList.add('active');
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function goBack() {
  show('s-form');
}

function switchMode(mode) {
  const domainBtn = document.getElementById('m-btn-domain');
  const compBtn = document.getElementById('m-btn-company');
  const domainCard = document.getElementById('form-domain-card');
  const compCard = document.getElementById('form-company-card');

  if (mode === 'domain') {
    domainBtn.classList.add('active');
    compBtn.classList.remove('active');
    domainCard.style.display = 'block';
    compCard.style.display = 'none';
  } else {
    compBtn.classList.add('active');
    domainBtn.classList.remove('active');
    domainCard.style.display = 'none';
    compCard.style.display = 'block';

    // Auto-sync skills & projects if already typed in domain form
    const fSkills = document.getElementById('f-skills').value.trim();
    const cSkills = document.getElementById('c-skills');
    if (fSkills && !cSkills.value.trim()) {
      cSkills.value = fSkills;
    }

    const fProjects = document.getElementById('f-projects').value.trim();
    const cProjects = document.getElementById('c-projects');
    if (fProjects && !cProjects.value.trim()) {
      cProjects.value = fProjects;
    }

    const fCgpa = document.getElementById('f-cgpa').value.trim();
    const cCgpa = document.getElementById('c-cgpa');
    if (fCgpa && !cCgpa.value.trim()) {
      cCgpa.value = fCgpa;
    }
  }
}

function switchTab(btn, paneId) {
  document.querySelectorAll('#s-result .tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('#s-result .tab-content').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  const el = document.getElementById(paneId);
  if (el) el.classList.add('active');
}

function switchCompTab(btn, paneId) {
  document.querySelectorAll('#s-company-result .tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.comp-tab-content').forEach(p => {
    p.classList.remove('active');
    p.style.display = 'none';
  });
  btn.classList.add('active');
  const target = document.getElementById(paneId);
  if (target) {
    target.classList.add('active');
    target.style.display = 'block';
  }
}

// ── Loading Animation ───────────────────────────────────────────────────────
const LOAD_STEPS = ['ls1', 'ls2', 'ls3', 'ls4', 'ls5'];
const LOAD_MSGS = [
  '📋 Reading inputs & requirements...',
  '🔍 Scanning technical gaps with Real AI...',
  '📊 Computing placement readiness & fit score...',
  '🗺️ Building custom cracking roadmap...',
  '✅ Finalizing intelligent report...',
];
const LOAD_PCTS = [15, 35, 60, 80, 95];

let loadTimer = null;
let loadStep = 0;

function startLoading(customTitle) {
  show('s-loading');
  loadStep = 0;

  if (customTitle) {
    document.querySelector('.loading-title').textContent = customTitle;
  } else {
    document.querySelector('.loading-title').textContent = 'AI is analyzing your profile';
  }

  LOAD_STEPS.forEach(id => {
    const el = document.getElementById(id);
    if (el) el.classList.remove('active', 'done');
  });

  document.getElementById('loading-bar').style.width = '0%';
  updateLoadStep(0);

  loadTimer = setInterval(() => {
    if (loadStep < LOAD_STEPS.length - 1) {
      loadStep++;
      updateLoadStep(loadStep);
    }
  }, 1100);
}

function updateLoadStep(i) {
  for (let j = 0; j < i; j++) {
    const el = document.getElementById(LOAD_STEPS[j]);
    if (el) {
      el.classList.remove('active');
      el.classList.add('done');
    }
  }
  const cur = document.getElementById(LOAD_STEPS[i]);
  if (cur) {
    cur.classList.add('active');
    cur.classList.remove('done');
  }

  document.getElementById('loading-msg').textContent = LOAD_MSGS[i];
  document.getElementById('loading-bar').style.width = LOAD_PCTS[i] + '%';
}

function stopLoading() {
  clearInterval(loadTimer);
  document.getElementById('loading-bar').style.width = '100%';
  LOAD_STEPS.forEach(id => {
    const el = document.getElementById(id);
    if (el) {
      el.classList.remove('active');
      el.classList.add('done');
    }
  });
}

function delay(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

// ── Toast notifications ────────────────────────────────────────────────────
function showError(msg) {
  const errDiv = document.createElement('div');
  errDiv.style.cssText = `
    position:fixed; bottom:24px; left:50%; transform:translateX(-50%);
    background:#1a0a0a; border:1px solid rgba(239,68,68,0.4);
    color:#fca5a5; padding:14px 24px; border-radius:12px;
    font-size:13px; font-weight:500; z-index:9999;
    box-shadow:0 8px 32px rgba(0,0,0,0.5);
    animation:slideUp 0.3s ease;
  `;
  errDiv.textContent = '⚠️ ' + msg;
  document.body.appendChild(errDiv);
  setTimeout(() => errDiv.remove(), 5000);
}

// ── Helper formatters ──────────────────────────────────────────────────────
function barColor(pct) {
  if (pct >= 75) return 'linear-gradient(90deg, #10b981, #34d399)';
  if (pct >= 55) return 'linear-gradient(90deg, #3b82f6, #38bdf8)';
  if (pct >= 35) return 'linear-gradient(90deg, #f59e0b, #fbbf24)';
  return 'linear-gradient(90deg, #ef4444, #f87171)';
}

function readinessBadgeClass(label) {
  if (!label) return 'badge-moderate';
  const l = label.toLowerCase();
  if (l.includes('ready') && !l.includes('not') && !l.includes('needs')) return 'badge-ready';
  if (l.includes('moderate') || l.includes('competitive')) return 'badge-moderate';
  if (l.includes('develop') || l.includes('needs')) return 'badge-develop';
  return 'badge-early';
}

function animateScoreRing(circleId, score) {
  const circle = document.getElementById(circleId);
  if (!circle) return;
  const circumference = 314;
  const offset = circumference - (circumference * score / 100);
  circle.style.transition = 'none';
  circle.style.strokeDashoffset = circumference;
  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      circle.style.transition = 'stroke-dashoffset 1.3s cubic-bezier(0.4, 0, 0.2, 1)';
      circle.style.strokeDashoffset = offset;
    });
  });
}

function escHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// ── Feature 1: Submit Career Domain Profile ────────────────────────────────
async function submitProfile() {
  const profile = {
    name:            document.getElementById('f-name').value.trim() || 'Danish Rajput',
    branch:          document.getElementById('f-branch').value.trim() || 'B.Tech CSE, 3rd Year',
    domain:          document.getElementById('f-domain').value,
    cgpa:            document.getElementById('f-cgpa').value || '8.2',
    skills:          document.getElementById('f-skills').value.trim(),
    projects:        document.getElementById('f-projects').value.trim(),
    certifications:  document.getElementById('f-certs').value.trim(),
    coding_activity: document.getElementById('f-coding').value.trim(),
    experience:      document.getElementById('f-exp').value.trim(),
  };

  startLoading('AI is analyzing your domain readiness...');

  try {
    const res = await fetch(API_ANALYZE, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(profile),
    });

    if (!res.ok) {
      const errText = await res.text();
      throw new Error(`Server error ${res.status}: ${errText}`);
    }

    const data = await res.json();
    if (data.error) throw new Error(data.error);

    stopLoading();
    await delay(400);
    renderResult(data);

  } catch (err) {
    stopLoading();
    show('s-form');
    showError('Analysis failed: ' + err.message);
  }
}

function renderResult(d) {
  const name = d.name || 'Danish Rajput';
  document.getElementById('r-name').textContent = name;
  document.getElementById('r-meta').textContent = `${d.branch || ''} · ${d.domain || ''}`;
  document.getElementById('r-avatar').textContent = name.charAt(0).toUpperCase();

  const score = Math.round(d.readiness_score || 0);
  document.getElementById('r-score').textContent = score + '%';
  animateScoreRing('score-ring-circle', score);

  const labelBadge = document.getElementById('r-label-badge');
  labelBadge.textContent = d.readiness_label || 'Placement Ready';
  labelBadge.className = 'readiness-label-badge ' + readinessBadgeClass(d.readiness_label);

  document.getElementById('r-summary-short').textContent =
    `${d.critical_gaps_count || 0} critical gaps · ${d.weeks_to_ready || 12} weeks to placement-ready`;

  document.getElementById('r-gaps').textContent = d.total_gaps || 0;
  document.getElementById('r-role').textContent = d.best_role || '—';
  document.getElementById('r-fit').textContent = Math.round(d.best_role_fit || 0) + '%';
  document.getElementById('r-time').textContent = (d.weeks_to_ready || 12) + ' wks';

  // Domain bars
  const bars = document.getElementById('r-domain-bars');
  bars.innerHTML = (d.domain_scores || []).map(item => {
    const pct = Math.round(item.score);
    return `<div class="bar-row">
      <span class="bar-name">${escHtml(item.domain)}</span>
      <div class="bar-bg">
        <div class="bar-fill" style="width:0%;background:${barColor(pct)};" data-target="${pct}"></div>
      </div>
      <span class="bar-pct">${pct}%</span>
    </div>`;
  }).join('');
  requestAnimationFrame(() => {
    bars.querySelectorAll('.bar-fill').forEach(el => {
      el.style.width = el.dataset.target + '%';
    });
  });

  // Gap tags
  const tagEl = document.getElementById('r-gap-tags');
  tagEl.innerHTML = (d.gap_tags || []).map(t => {
    const cls = t.type === 'missing' ? 'tag-red' : t.type === 'weak' ? 'tag-amber' : 'tag-green';
    const icon = t.type === 'missing' ? '✕' : t.type === 'weak' ? '~' : '✓';
    return `<span class="tag ${cls}">${icon} ${escHtml(t.skill)}</span>`;
  }).join('');

  document.getElementById('r-summary').textContent = d.summary || '';

  // Critical / weak gaps
  function renderGapList(items) {
    if (!items || items.length === 0) {
      return '<p style="color:var(--text-3);font-size:13px;padding:12px 0">None identified — great job!</p>';
    }
    return items.map(g =>
      `<div class="gap-item">
        <strong>${escHtml(g.skill)}</strong>
        <p>${escHtml(g.reason)}</p>
      </div>`
    ).join('');
  }
  document.getElementById('r-critical-gaps').innerHTML = renderGapList(d.critical_gaps);
  document.getElementById('r-weak-gaps').innerHTML = renderGapList(d.weak_gaps);

  // Recommendations
  document.getElementById('r-recs').innerHTML = (d.recommendations || []).map((r, i) =>
    `<div class="rec-item">
      <div class="rec-num">${i + 1}</div>
      <div>
        <div class="rec-title">${escHtml(r.title)}</div>
        <div class="rec-meta">${escHtml(r.meta)}</div>
      </div>
    </div>`
  ).join('');

  // Roadmap
  document.getElementById('r-roadmap').innerHTML = (d.roadmap || []).map((step, i) => {
    const cls = step.status === 'done' ? 'done' : step.status === 'current' ? 'current' : 'todo';
    const lbl = step.status === 'done' ? '✓' : step.status === 'current' ? '▶' : (i + 1);
    return `<div class="step-row">
      <div class="step-num ${cls}">${lbl}</div>
      <div>
        <div class="step-title">${escHtml(step.title)}</div>
        <div class="step-sub">${escHtml(step.detail)}</div>
      </div>
    </div>`;
  }).join('');

  // Certifications
  document.getElementById('r-certs').innerHTML = (d.certifications || []).map(c => {
    const badgeCls = c.status === 'priority' ? 'tag-amber' : 'tag-blue';
    const badgeLbl = c.status === 'priority' ? '🎯 Priority' : '⭐ Recommended';
    return `<div class="cert-card">
      <span class="tag ${badgeCls}" style="align-self:flex-start">${badgeLbl}</span>
      <div class="cert-name">${escHtml(c.name)}</div>
      <div class="cert-meta">${escHtml(c.meta)}</div>
    </div>`;
  }).join('');

  // Reset tab to overview
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.tab-content').forEach(p => p.classList.remove('active'));
  document.getElementById('tab-overview').classList.add('active');
  document.getElementById('t-overview').classList.add('active');

  show('s-result');
}

// ── Feature 2: Submit Company & LinkedIn Match ──────────────────────────────
async function submitCompanyProfile() {
  const company = document.getElementById('c-company').value.trim() || 'Google';
  const role = document.getElementById('c-role').value.trim() || 'Software Development Engineer';
  const jobUrl = document.getElementById('c-url').value.trim();
  const jobDesc = document.getElementById('c-desc').value.trim();
  const skills = document.getElementById('c-skills').value.trim() || 'Python, SQL, Data Structures';
  const projects = document.getElementById('c-projects').value.trim();
  const cgpa = document.getElementById('c-cgpa').value.trim() || '8.0';

  startLoading(`AI is analyzing job requirements for ${company}...`);

  try {
    const res = await fetch(API_COMPANY, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        company: company,
        role: role,
        job_url: jobUrl,
        job_desc: jobDesc,
        skills: skills,
        projects: projects,
        cgpa: cgpa
      }),
    });

    if (!res.ok) {
      const errText = await res.text();
      throw new Error(`Server error ${res.status}: ${errText}`);
    }

    const data = await res.json();
    if (data.error) throw new Error(data.error);

    stopLoading();
    await delay(400);
    renderCompanyResult(data);

  } catch (err) {
    stopLoading();
    show('s-form');
    showError('Company analysis failed: ' + err.message);
  }
}

function renderCompanyResult(d) {
  const company = d.company || 'Company';
  const role = d.role || 'Role';

  document.getElementById('cr-company-role').textContent = `${role} at ${company}`;

  const score = Math.round(d.match_score || 70);
  document.getElementById('cr-score').textContent = score + '%';
  animateScoreRing('comp-score-ring-circle', score);

  const statusBadge = document.getElementById('cr-status-badge');
  statusBadge.textContent = d.match_status || 'Competitive with Gaps';
  statusBadge.className = 'readiness-label-badge ' + readinessBadgeClass(d.match_status);

  document.getElementById('cr-focus-text').textContent = d.company_focus || `${company} core hiring focus`;

  // Quick 4 metrics
  const matching = d.matching_skills || [];
  const missing = d.missing_skills || [];
  document.getElementById('crm-score').textContent = score + '%';
  document.getElementById('crm-matched').textContent = matching.length;
  document.getElementById('crm-missing').textContent = missing.length;

  // Section 1: Overview
  document.getElementById('cr-overview-focus').textContent =
    d.company_focus || `${company} values strong core computer science fundamentals, problem solving, and hands-on coding.`;
  document.getElementById('cr-simple-summary').textContent =
    d.summary_simple || `You have ${matching.length} matching skills for ${company}. Completing the ${missing.length} missing skills will boost your selection chances significantly.`;
  document.getElementById('cr-verdict-box').textContent =
    d.verdict || `Spend 3 to 4 weeks on the identified gaps to be competitive for ${company}'s interview process.`;

  // Section 2: Matching Skills
  const matchWrap = document.getElementById('cr-matching-skills');
  if (matching.length > 0) {
    matchWrap.innerHTML = matching.map(s => `<span class="tag tag-green">✓ ${escHtml(s)}</span>`).join('');
  } else {
    matchWrap.innerHTML = '<span class="tag tag-blue">Foundational CS Exposure</span>';
  }

  // Section 2: Missing Skills
  const missingWrap = document.getElementById('cr-missing-skills');
  if (missing.length > 0) {
    missingWrap.innerHTML = missing.map(m => {
      const skillName = typeof m === 'object' ? m.skill : m;
      const whyText = typeof m === 'object' ? m.why : `Required for ${company} technical interviews`;
      const impText = (typeof m === 'object' && m.importance) ? m.importance : 'High Priority';
      return `
        <div class="missing-skill-row">
          <div class="missing-skill-left">
            <strong>${escHtml(skillName)}</strong>
            <span>${escHtml(whyText)}</span>
          </div>
          <span class="badge-importance">${escHtml(impText)}</span>
        </div>
      `;
    }).join('');
  } else {
    missingWrap.innerHTML = '<p style="color:var(--text-3);font-size:13px;padding:12px 0">No major critical gaps identified!</p>';
  }

  // Section 3: Resume & Projects Advice
  const resumeWrap = document.getElementById('cr-resume-checklist');
  const tips = d.resume_tips || [
    `Add at least one complete project relevant to ${company}'s tech stack on your resume.`,
    "Highlight measurable outcomes (e.g. 'improved speed by 20%', 'built for 100+ users').",
    `Include keywords from ${role} job description in your resume skills section.`
  ];
  resumeWrap.innerHTML = tips.map((tip, idx) => `
    <div style="display:flex;align-items:flex-start;gap:12px;padding:12px 14px;background:rgba(255,255,255,0.02);border:1px solid var(--glass-border);border-radius:8px;margin-bottom:8px;">
      <div style="width:22px;height:22px;border-radius:50%;background:rgba(124,58,237,0.2);color:var(--primary-light);font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:1px;">${idx + 1}</div>
      <p style="font-size:13px;color:var(--text);line-height:1.5;">${escHtml(tip)}</p>
    </div>
  `).join('');

  // Section 4: Interview Rounds
  const roundsWrap = document.getElementById('cr-interview-rounds');
  const rounds = d.interview_rounds || [];
  if (rounds.length > 0) {
    roundsWrap.innerHTML = rounds.map((r, idx) => `
      <div class="round-step-item">
        <div class="round-step-num">${idx + 1}</div>
        <div class="round-step-body">
          <h4>${escHtml(r.round || 'Technical Round')}</h4>
          <p>${escHtml(r.focus || 'Problem solving & domain skills')}</p>
        </div>
      </div>
    `).join('');
  } else {
    roundsWrap.innerHTML = '<p style="color:var(--text-3);font-size:12px;">Standard 3-round technical assessment and interview process.</p>';
  }

  // Section 5: 30-Day Action Plan
  const planWrap = document.getElementById('cr-action-plan');
  const plan = d.action_plan_30_days || [];
  if (plan.length > 0) {
    planWrap.innerHTML = plan.map(p => `
      <div class="action-plan-card">
        <div class="action-plan-tag">${escHtml(p.day_range || 'Phase')}</div>
        <div style="font-size:13px;font-weight:600;color:var(--text);margin-bottom:4px;">${escHtml(p.phase || 'Action Step')}</div>
        <div class="action-plan-text">${escHtml(p.task || 'Core preparation')}</div>
      </div>
    `).join('');
  } else {
    planWrap.innerHTML = '<p style="color:var(--text-3);font-size:12px;">Review fundamentals and practice targeted coding problems.</p>';
  }

  // Reset to first tab in company results
  document.querySelectorAll('#s-company-result .tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.comp-tab-content').forEach(p => {
    p.classList.remove('active');
    p.style.display = 'none';
  });
  const firstTabBtn = document.getElementById('ctab-overview');
  const firstPane = document.getElementById('ct-overview');
  if (firstTabBtn) firstTabBtn.classList.add('active');
  if (firstPane) {
    firstPane.classList.add('active');
    firstPane.style.display = 'block';
  }

  show('s-company-result');
}

// ── Slide-up animation ──────────────────────────────────────────────────────
const style = document.createElement('style');
style.textContent = `
  @keyframes slideUp {
    from { transform: translateX(-50%) translateY(20px); opacity: 0; }
    to   { transform: translateX(-50%) translateY(0); opacity: 1; }
  }
`;
document.head.appendChild(style);
