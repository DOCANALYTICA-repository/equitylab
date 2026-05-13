function escapeHtml(e){if(e==null)return"";const t=document.createElement("div");return t.textContent=e.toString(),t.innerHTML}function getSentimentClass(e){if(!e)return"";const t=e.toLowerCase();return t.includes("positive")||t.includes("favorable")||t.includes("strong")?"text-positive":t.includes("negative")||t.includes("unfavorable")||t.includes("weak")?"text-negative":t.includes("neutral")||t.includes("mixed")?"text-neutral":""}function formatTimestamp(e){if(!e)return"Unknown time";try{return new Date(e).toLocaleString("en-IN",{year:"numeric",month:"short",day:"numeric",hour:"2-digit",minute:"2-digit",timeZoneName:"short"})}catch{return e}}function formatTechnicalLabel(e){return{sma_50:"50-Day SMA",sma_200:"200-Day SMA",current_price:"Current Price",rsi:"RSI",period:"Period",trend_direction:"Trend",change_1d:"1-Day Change",change_5d:"5-Day Change",change_20d:"20-Day Change"}[e]||e.replace(/_/g," ").toUpperCase()}function formatTechnicalValue(e,t){return e.startsWith("change_")?`${t>=0?"+":""}${t.toFixed(2)}%`:e==="rsi"?t.toFixed(2):e.includes("price")||e.includes("sma")?`\u20B9${t.toFixed(2)}`:e==="period"?t.toString():e==="trend_direction"?t.charAt(0).toUpperCase()+t.slice(1):typeof t=="number"?t.toFixed(2):escapeHtml(t.toString())}function formatAlignmentClassification(e){return{aligned_bullish:"\u2713 Aligned Bullish",aligned_bearish:"\u2713 Aligned Bearish",fundamental_led:"\u2192 Fundamental Led",technical_led:"\u2192 Technical Led",conflicted:"\u26A1 Conflicted Signals",insufficient_data:"? Insufficient Data"}[e]||"Unknown"}let collapsibleCounter=0;function getUniqueId(e){return`${e}_${collapsibleCounter++}`}function showReflectionAcknowledgment(e){const t=e.nextElementSibling;t&&t.classList.contains("reflection-acknowledged")&&(e.value.trim().length>0?t.classList.add("show"):t.classList.remove("show"))}window.escapeHtml=escapeHtml,window.getSentimentClass=getSentimentClass,window.formatTimestamp=formatTimestamp,window.formatTechnicalLabel=formatTechnicalLabel,window.formatTechnicalValue=formatTechnicalValue,window.formatAlignmentClassification=formatAlignmentClassification,window.getUniqueId=getUniqueId,window.showReflectionAcknowledgment=showReflectionAcknowledgment;function createCard(e,t=null,n=""){let s=`<div class="card mb-6 ${n}">`;return t&&(s+=`<div class="card-header">${t}</div>`),s+=`<div class="card-body">${e}</div>`,s+="</div>",s}function createTrendBadge(e){return`<span class="trend-badge trend-${e}">${escapeHtml(e)}</span>`}function createConfidenceBadge(e){return`<span class="confidence-badge confidence-${e}">${escapeHtml(e)}</span>`}function createStatusBadge(e,t="neutral"){return`<span class="status-badge status-badge-${t}">${escapeHtml(e)}</span>`}function createModeBadge(e){const t=(e||"guided").toLowerCase(),n={quick:"Quick Overview",guided:"Guided Analysis",deep:"Deep Dive"},s={quick:"info",guided:"fundamental",deep:"judgment"};return createStatusBadge(n[t]||"Guided Analysis",s[t]||"neutral")}function createLearningCheckpoint(e,t=[],n="",s="Take Quiz",i=""){const o=Array.isArray(t)?t.filter(Boolean):[];let a='<div class="learning-checkpoint">';return a+=`<div class="learning-checkpoint-title">${escapeHtml(e||"Learning checkpoint")}</div>`,i&&(a+=`<p class="learning-checkpoint-note">${escapeHtml(i)}</p>`),o.length>0&&(a+='<ul class="learning-checkpoint-prompts">',o.forEach(r=>{a+=`<li>${escapeHtml(r)}</li>`}),a+="</ul>"),n&&(a+='<div class="learning-checkpoint-actions">',a+=`<a class="learning-checkpoint-cta" href="${escapeHtml(n)}">${escapeHtml(s||"Take Quiz")}</a>`,a+="</div>"),a+="</div>",createCard(a,'<h6 class="card-title">\u{1F9ED} Learning checkpoint</h6>',"learning-checkpoint-card")}function createRegimeBadge(e){return`<span class="technical-regime-badge regime-${e}">${escapeHtml(e)}</span>`}function createSectionOverview(e,t=""){return`<div class="section-overview section-overview-${t}">${e}</div>`}function createWhyMattersBox(e){return`<div class="why-matters-box"><strong>Why this matters:</strong> ${e}</div>`}function createAnalystThinkingBox(e){return`<div class="analyst-thinking-box"><strong>\u{1F4AD} How an analyst might think about this:</strong> ${e}</div>`}function createCollapsibleSection(e,t="Show details",n="collapsible"){const s=getUniqueId(`${n}_btn`),i=getUniqueId(`${n}_content`),o=escapeHtml(t),a=escapeHtml(t.replace(/^Show\b/i,"Hide"));let r='<div class="collapsible-section">';return r+=`<button type="button" class="collapsible-toggle" id="${s}" aria-expanded="false" aria-controls="${i}" data-collapsible-label="${o}" data-collapsible-expanded-label="${a}" onclick="toggleCollapsible('${s}', '${i}')">`,r+=`<span class="collapsible-toggle-label">${o}</span> <span class="toggle-icon" aria-hidden="true">\u25BC</span>`,r+="</button>",r+=`<div class="collapsible-content collapsed" id="${i}" role="region" aria-hidden="true">`,r+=`<div class="collapsible-inner">${e}</div>`,r+="</div>",r+="</div>",r}function createDataUnavailableBox(e,t,n){return`
        <div class="data-unavailable-box">
            <div class="unavailable-icon">${e}</div>
            <div class="unavailable-title">${escapeHtml(t)}</div>
            <div class="unavailable-explanation">${escapeHtml(n)}</div>
        </div>
    `}function createSectionHeader(e,t,n=""){let s='<h5 class="flex items-center gap-2">';return s+=`<span class="font-bold text-text-primary text-xl">${e} ${escapeHtml(t)}</span>`,n&&(s+=`<span class="section-difficulty ${n.toLowerCase()} ml-3 px-2 py-0.5 rounded-full text-xs font-medium border border-dark-border bg-dark-surface">${escapeHtml(n)}</span>`),s+="</h5>",s}function createSectionRole(e){return`<div class="section-role">${escapeHtml(e)}</div>`}function createMetricValueRow(e,t,n,s){const i=n==="improving"||n==="positive"?"positive":n==="declining"||n==="negative"?"negative":"";let o='<div class="metric-value-row">';return e!=="N/A"?o+=`<div class="metric-value ${i}">${e}${t}</div>`:o+='<div class="metric-value value-muted">N/A</div>',o+=createTrendBadge(n),o+=createConfidenceBadge(s),o+="</div>",o}function createMetricGauge(e,t){if(e==="N/A"||isNaN(e))return"";const n=Math.min(Math.abs(parseFloat(e)),100);let s="stroke-accent-fundamental";t==="improving"||t==="positive"?s="stroke-status-success":(t==="declining"||t==="negative")&&(s="stroke-status-warning");const o=Math.PI*40,a=o-n/100*o;return`
        <div class="metric-gauge-speedometer flex flex-col items-center justify-center py-2 relative">
            <svg class="w-32 h-16 drop-shadow-md" viewBox="0 0 100 50">
                <!-- Background Arc -->
                <path d="M 10 50 A 40 40 0 0 1 90 50" 
                      fill="none" 
                      class="stroke-dark-hover" 
                      stroke-width="12" 
                      stroke-linecap="round"/>
                
                <!-- Foreground Animated Arc -->
                <path d="M 10 50 A 40 40 0 0 1 90 50" 
                      fill="none" 
                      class="gauge-anim ${s}" 
                      stroke-width="12" 
                      stroke-linecap="round"
                      style="stroke-dasharray: ${o}; stroke-dashoffset: ${o}; --target-offset: ${a};"
                />
            </svg>
            <div class="absolute bottom-1 text-center w-full font-bold text-lg text-text-primary">
                ${n.toFixed(0)}<span class="text-xs text-text-muted ml-0.5">Strength</span>
            </div>
        </div>
    `}function createDriverDetailItem(e,t){return`<div class="driver-detail-item"><span class="driver-detail-label">${escapeHtml(e)}:</span><span>${escapeHtml(t)}</span></div>`}function createErrorMessage(e){return`
        <div class="error-message" role="alert">
            <h5 class="error-heading">\u26A0\uFE0F Analysis Failed</h5>
            <p class="error-text">${escapeHtml(e)}</p>
        </div>
    `}function createSkeletonLoader(){return`
        <div class="space-y-6 animate-pulse">
            <div class="space-y-2">
                <div class="h-8 bg-dark-hover rounded w-3/4"></div>
                <div class="h-4 bg-dark-hover rounded w-2/5"></div>
            </div>
            
            <div class="h-12 bg-dark-hover rounded"></div>
            
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                <div class="h-32 bg-dark-hover rounded"></div>
                <div class="h-32 bg-dark-hover rounded"></div>
                <div class="h-32 bg-dark-hover rounded"></div>
            </div>
            
            <div class="space-y-2">
                <div class="h-4 bg-dark-hover rounded"></div>
                <div class="h-4 bg-dark-hover rounded w-3/5"></div>
                <div class="h-4 bg-dark-hover rounded w-4/5"></div>
            </div>
        </div>
    `}function toggleCollapsible(e,t){const n=document.getElementById(e),s=document.getElementById(t);if(n&&s){const i=s.classList.contains("expanded"),o=n.querySelector(".collapsible-toggle-label"),a=n.getAttribute("data-collapsible-label")||"",r=n.getAttribute("data-collapsible-expanded-label")||a.replace(/^Show\b/i,"Hide");n.classList.toggle("expanded",!i),s.classList.toggle("expanded",!i),s.classList.toggle("collapsed",i),n.setAttribute("aria-expanded",String(!i)),s.setAttribute("aria-hidden",String(i)),o&&(o.textContent=i?a:r)}}function getQuizData(e){return{industry:[{question:"Why is understanding industry context important before analyzing a single company?",options:["It tells you which stock to buy","It helps distinguish company-specific performance from sector-wide trends","It guarantees higher returns","It eliminates all investment risk"],correct:1,explanation:"Industry context helps you understand if a company's performance is unique to them or part of a broader sector pattern. This distinction is crucial for informed analysis."},{question:"If a company's profit margin is 15% and the industry average is 12%, what does this suggest?",options:["The company will definitely outperform","The company has worse efficiency than peers","The company may have competitive advantages worth investigating","The industry average is incorrect"],correct:2,explanation:"A higher-than-average margin suggests potential competitive advantages like better cost control, pricing power, or operational efficiency \u2014 all worth deeper investigation."}],fundamental:[{question:"What does a high P/E ratio typically indicate?",options:["The stock is guaranteed to be overvalued","Investors expect higher growth or are willing to pay a premium","The company has low earnings","The stock price is about to crash"],correct:1,explanation:"A high P/E ratio often reflects investor expectations of future growth. It's not inherently good or bad \u2014 context matters, including industry norms and growth prospects."},{question:"If a company has high debt-to-equity ratio, what should you consider?",options:["Immediately avoid the stock","The industry norms and the company's ability to service debt","Only the current stock price","It doesn't matter for analysis"],correct:1,explanation:"High debt isn't automatically bad. Capital-intensive industries often carry more debt. The key is whether the company can service it and how it compares to industry peers."},{question:"What does ROE (Return on Equity) measure?",options:["How much revenue the company generates","How efficiently a company uses shareholder equity to generate profit","The company's stock price performance","The total value of company assets"],correct:1,explanation:"ROE shows how effectively management is using shareholders' equity to generate profits. Higher ROE (relative to industry) can indicate efficient management and strong competitive position."}],technical:[{question:"What does a moving average crossover signal represent?",options:["A guaranteed buy or sell signal","A potential change in price trend direction","The exact future price","The company's financial health"],correct:1,explanation:"Moving average crossovers are used to identify potential trend changes. They're indicators, not guarantees \u2014 traders use them as one of many tools to inform decisions."},{question:"If RSI is above 70, what does this suggest?",options:["The stock is guaranteed to fall","The stock may be overbought, worth monitoring for reversal","You should immediately sell","The stock will keep rising forever"],correct:1,explanation:"RSI above 70 suggests potential overbought conditions \u2014 meaning momentum may be unsustainable. However, strong trends can stay overbought for extended periods. It's a signal to watch, not a trading command."}]}[e]||[]}function renderQuiz(e,t,n=!1){if(!t||!Array.isArray(t)||t.length===0||!n)return"";let s='<div class="quiz-section">';return s+="<h6>\u{1F4DD} Test Your Understanding</h6>",t.forEach((i,o)=>{const a=`quiz_${e}_${o}`;s+=`<div class="quiz-question" id="${a}">`,s+=`<div class="quiz-question-text">${escapeHtml(i.question)}</div>`,s+='<div class="quiz-options">',i.options.forEach((r,l)=>{const c=`${a}_opt_${l}`;s+=`
                <div class="quiz-option" data-quiz-id="${a}">
                    <input 
                        type="radio" 
                        name="${a}" 
                        id="${c}" 
                        value="${l}"
                        onchange="submitQuizAnswer('${e}', ${o}, ${l}, ${i.correct}, this)"
                    >
                    <label for="${c}">${escapeHtml(r)}</label>
                </div>
            `}),s+="</div>",s+=`<div class="quiz-feedback" id="${a}_feedback"></div>`,s+="</div>"}),s+="</div>",s}function submitQuizAnswer(e,t,n,s,i){const o=`quiz_${e}_${t}`,a=document.getElementById(`${o}_feedback`);document.getElementById(o).querySelectorAll('input[type="radio"]').forEach(u=>u.disabled=!0);const d=getQuizData(e)[t],m=n===s;fetch("/api/submit-quiz",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({section:e,question_id:t,answer:n,correct:s})}).catch(u=>console.log("Quiz tracking error:",u)),m?(a.className="quiz-feedback quiz-correct",a.innerHTML=`
            <div class="feedback-icon">\u2713</div>
            <div class="feedback-text">
                <strong>Correct!</strong><br>
                ${escapeHtml(d.explanation)}
            </div>
        `):(a.className="quiz-feedback quiz-incorrect",a.innerHTML=`
            <div class="feedback-icon">\u2717</div>
            <div class="feedback-text">
                <strong>Not quite.</strong><br>
                ${escapeHtml(d.explanation)}
            </div>
        `)}function getDominantSignals(e){const t=[];return e.signal_alignment&&e.signal_alignment.dominant_signals&&e.signal_alignment.dominant_signals.slice(0,2).forEach(n=>{t.push({name:n.metric_name||"Unknown metric",reason:`High impact in ${n.domain||"analysis"} (${Math.abs(n.impact_score||0).toFixed(1)})`})}),t.length===0&&e.fundamental_analysis&&e.fundamental_analysis.metric_results&&e.fundamental_analysis.metric_results.filter(n=>n.confidence_level==="high"||n.confidence_level==="medium").slice(0,2).forEach(n=>{t.push({name:n.metric_name||"Unknown",reason:`${n.trend_direction||"stable"} trend with ${n.confidence_level||"low"} confidence`})}),t}function getConflictsAndRisks(e){const t=[];if(e.signal_alignment&&e.signal_alignment.conflicting_signals&&e.signal_alignment.conflicting_signals.slice(0,2).forEach(n=>{t.push(`${n.metric_name||"Signal"} shows divergence from dominant view`)}),e.fundamental_analysis&&e.fundamental_analysis.summary&&e.fundamental_analysis.summary.key_risks){const n=e.fundamental_analysis.summary.key_risks.slice(0,1);t.push(...n)}if(e.insight_attribution&&e.insight_attribution.drag_factors&&e.insight_attribution.drag_factors.length>0){const n=e.insight_attribution.drag_factors[0];n.metric_name&&t.push(`${n.metric_name} acts as offsetting factor`)}return t}function getEvidenceBalance(e){if(!e.signal_alignment)return"Insufficient data for balance assessment";const n=e.signal_alignment.alignment_classification||"";return n.includes("fundamental_led")?"Fundamentals dominant \u2014 technical signals weaker or lagging":n.includes("technical_led")?"Technicals dominant \u2014 fundamental signals weaker or slower":n.includes("aligned_bullish")?"Aligned bullish \u2014 both fundamental and technical signals agree":n.includes("aligned_bearish")?"Aligned bearish \u2014 both fundamental and technical signals agree":n.includes("conflicted")?"Mixed \u2014 fundamental and technical signals in conflict":"Neutral \u2014 signals are balanced or inconclusive"}function getOverallConfidence(e){let t=0,n=0,s=0;e.fundamental_analysis&&e.fundamental_analysis.metric_results&&e.fundamental_analysis.metric_results.forEach(a=>{s++,a.confidence_level==="high"&&t++,a.confidence_level==="low"&&n++}),e.technical_analysis&&e.technical_analysis.metric_results&&e.technical_analysis.metric_results.forEach(a=>{s++,a.confidence_level==="high"&&t++,a.confidence_level==="low"&&n++});const i=e.signal_alignment?.fundamental_confidence||"low",o=e.signal_alignment?.technical_confidence||"low";return i==="high"&&o==="high"?"High \u2014 both fundamental and technical views have strong confidence":i==="high"||o==="high"?"Medium \u2014 one domain shows high confidence, other is uncertain":n>t?"Low \u2014 majority of signals have low confidence or data limitations":"Medium \u2014 mixed confidence across signals, exercise caution"}function generateScenarioQuestions(e){const t=[];if(e.signal_alignment){const n=e.signal_alignment.alignment_classification||"";n.includes("fundamental_led")?t.push("If price momentum reverses while fundamentals remain strong, how would that affect your view?"):n.includes("technical_led")?t.push("If fundamental metrics deteriorate while technicals stay bullish, which signal would you trust?"):n.includes("aligned")?t.push("What could break this alignment? Which domain is more vulnerable to change?"):t.push("Given the conflicting signals, what new information would tip the balance?")}if(e.fundamental_analysis&&e.fundamental_analysis.metric_results&&e.fundamental_analysis.metric_results.length>0){const n=e.fundamental_analysis.metric_results[0],s=n.metric_name||"key metric";n.trend_direction==="increasing"||n.trend_direction==="improving"?t.push(`If ${s.toLowerCase()} reverses next quarter, which part of this analysis breaks first?`):t.push(`If ${s.toLowerCase()} improves, would that change the overall picture materially?`)}return t.push("Which signal here would you rely on last, and why?"),t.push("What new information would most challenge the current balance of evidence?"),t}function renderFundamentalAnalysis(e,t="guided"){if(!e)return"";let n=`
    <div id="section-fundamental" class="analysis-section feature-reveal">
      ${createSectionHeader("\u{1F4CA}","Fundamental Analysis","Beginner")}
      ${createSectionRole("This section analyzes the company's financial health and performance using key metrics.")}
  `,s=`
    <div class="space-y-6">
      ${renderMetricSummary(e.summary)}
      ${renderKeyMetrics(e.metric_results)}
    </div>
  `;return n+=createCard(s),n+="</div>",n}function renderMetricSummary(e){return e?`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Fundamental Summary</h3>
      <p class="text-text-secondary">${e.overall_fundamental_quality}</p>
    </div>
  `:""}function renderKeyMetrics(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Metrics</h3>
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-dark-border">
          <thead class="bg-dark-hover">
            <tr>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-text-secondary uppercase tracking-wider">Metric</th>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-text-secondary uppercase tracking-wider">Value</th>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-text-secondary uppercase tracking-wider">Interpretation</th>
            </tr>
          </thead>
          <tbody class="bg-dark-surface divide-y divide-dark-border">${e.map(n=>{const s=n.computed_value!==null&&n.computed_value!==void 0?n.computed_value:"N/A",i=escapeHtml(n.unit||""),o=n.trend_direction||"neutral";return`
    <tr class="odd:bg-dark-surface even:bg-dark-hover">
      <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-text-primary">${escapeHtml(n.metric_name||"Unknown")}</td>
      <td class="px-6 py-4 whitespace-nowrap text-sm text-text-primary ${getSentimentClass(o)}">${s}${i}</td>
      <td class="px-6 py-4 text-sm text-text-secondary">${escapeHtml(n.explanation||"")}</td>
    </tr>
  `}).join("")}</tbody>
        </table>
      </div>
    </div>
  `}function renderTechnicalAnalysis(e,t="guided"){if(!e)return"";let n=`
    <div id="section-technical" class="analysis-section feature-reveal">
      ${createSectionHeader("\u{1F4C8}","Technical Analysis","Intermediate")}
      ${createSectionRole("This section analyzes the stock's price movements and patterns to identify potential trading opportunities.")}
  `,s=`
    <div class="space-y-6">
      ${renderOverallTechnicalState(e.summary)}
      ${renderTechnicalIndicators(e.metric_results)}
    </div>
  `;return n+=createCard(s),n+="</div>",n}function renderOverallTechnicalState(e){return e?`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Technical Overview</h3>
      <p class="text-text-secondary">${e.overall_technical_state}</p>
      ${e.trend_description?`<p class="text-text-secondary mt-2">${e.trend_description}</p>`:""}
    </div>
  `:""}function renderTechnicalIndicators(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Indicators</h3>
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-dark-border">
          <thead class="bg-dark-hover">
            <tr>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-text-secondary uppercase tracking-wider">Indicator</th>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-text-secondary uppercase tracking-wider">Value</th>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-text-secondary uppercase tracking-wider">Interpretation</th>
            </tr>
          </thead>
          <tbody class="bg-dark-surface divide-y divide-dark-border">${e.map(n=>{const s=n.regime||"unavailable";return`
    <tr class="odd:bg-dark-surface even:bg-dark-hover">
      <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-text-primary">${formatTechnicalLabel(n.indicator_name||"Unknown")}</td>
      <td class="px-6 py-4 whitespace-nowrap text-sm text-text-primary ${getSentimentClass(s)}">${formatTechnicalValue(n.indicator_name,s)}</td>
      <td class="px-6 py-4 text-sm text-text-secondary">${escapeHtml(n.explanation||"")}</td>
    </tr>
  `}).join("")}</tbody>
        </table>
      </div>
    </div>
  `}function renderIndustryContext(e,t="guided"){if(!e)return"";let n=`
    <div id="section-industry" class="analysis-section feature-reveal">
      ${createSectionHeader("\u{1F3ED}","Industry Context","Beginner")}
      ${createSectionRole("This section provides context about typical industry norms and how this company compares.")}
  `,s=`
    <div class="space-y-6">
      ${renderIndustryOverview(e)}
      ${renderIndustrySnapshot(e.industry_snapshot)}
      ${renderCompanyContext(e.company_context)}
    </div>
  `;return n+=createCard(s),n+="</div>",n}function renderIndustryOverview(e){return`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">${escapeHtml(e.sector||"Unknown Sector")}</h3>
      <p class="text-text-secondary">${escapeHtml(e.sub_sector||"Unknown Sub-sector")}</p>
    </div>
  `}function renderIndustrySnapshot(e){return e?`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-3">Industry Characteristics</h3>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        ${e.cyclicality?`
        <div class="bg-dark-surface p-4 rounded-lg border border-dark-border">
          <h4 class="font-medium text-text-primary mb-1">Cyclicality</h4>
          <p class="text-lg text-accent-industry font-semibold mb-1">${escapeHtml(e.cyclicality.nature)}</p>
          <p class="text-sm text-text-secondary">${escapeHtml(e.cyclicality.explanation)}</p>
        </div>`:""}
        
        ${e.capital_intensity?`
        <div class="bg-dark-surface p-4 rounded-lg border border-dark-border">
          <h4 class="font-medium text-text-primary mb-1">Capital Intensity</h4>
          <p class="text-lg text-accent-industry font-semibold mb-1">${escapeHtml(e.capital_intensity.level)}</p>
          <p class="text-sm text-text-secondary">${escapeHtml(e.capital_intensity.explanation)}</p>
        </div>`:""}
        
        ${e.margin_profile?`
        <div class="bg-dark-surface p-4 rounded-lg border border-dark-border md:col-span-2">
          <h4 class="font-medium text-text-primary mb-2">Typical Margin Profile</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <span class="text-text-secondary text-sm block">Gross Margin:</span>
              <span class="text-text-primary font-medium">${escapeHtml(e.margin_profile.typical_gross_margin_range||"N/A")}</span>
            </div>
            <div>
              <span class="text-text-secondary text-sm block">Operating Margin:</span>
              <span class="text-text-primary font-medium">${escapeHtml(e.margin_profile.typical_operating_margin_range||"N/A")}</span>
            </div>
          </div>
          ${e.margin_profile.context?`<p class="text-sm text-text-secondary mt-2">${escapeHtml(e.margin_profile.context)}</p>`:""}
        </div>`:""}
      </div>
    </div>
  `:""}function renderCompanyContext(e){return!e||!e.metrics||e.metrics.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Company vs Industry</h3>
      <ul class="list-disc list-inside space-y-2">
        ${e.metrics.map(n=>`
    <li class="leading-relaxed">
      <span class="font-medium text-text-primary">${escapeHtml(n.metric_name)}:</span>
      <span class="text-text-secondary">${escapeHtml(n.company_position)}</span>
    </li>
  `).join("")}
      </ul>
    </div>
  `}function renderIndustryToFundamentalBridge(e,t){return`
    <div class="cross-section-bridge mt-6 p-4 bg-dark-hover rounded-lg border-l-4 border-accent-industry">
      <div class="flex items-center gap-2 mb-2">
        <span class="text-xl">\u{1F309}</span>
        <h4 class="font-semibold text-text-primary">Bridge to Fundamentals</h4>
      </div>
      <p class="text-text-secondary">Keep these industry norms in mind as we analyze the company's specific fundamental metrics next.</p>
    </div>
  `}function renderAttribution(e){if(!e)return"";let t=`
    <div id="section-attribution" class="analysis-section feature-reveal attribution-section">
      ${createSectionHeader("\u{1F4D6}","Evidence Trail","Intermediate")}
      ${createSectionRole("This section compiles the sources and insights that form the basis of the analysis.")}`,n=`
    <div class="space-y-6">
      ${renderAttributionSummary(e.summary)}
      ${renderSources(e.sources)}
      ${renderKeyInsights(e.key_insights)}
      ${renderIndustryCompanyAttribution(e.industry_company_attribution)}
    </div>
    `;return t+=createCard(n),t+="</div>",t}function renderAttributionSummary(e){return e?`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Attribution Summary</h3>
      <p class="text-text-secondary">${e.overall_attribution_summary}</p>
    </div>
  `:""}function renderSources(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Sources</h3>
      <ul class="list-disc list-inside space-y-2 text-text-secondary">
        ${e.map(n=>`
    <li class="leading-relaxed group">
      ${n.source_url?`<a href="${n.source_url}" target="_blank" rel="noopener noreferrer" class="text-blue-400 hover:text-blue-300 font-medium">`:'<span class="text-text-primary">'}
        ${n.title||n.source_url||"Untitled Source"}
      ${n.source_url?"</a>":"</span>"}
      ${n.summary?`<p class="text-sm text-text-secondary mt-1 ml-4">${n.summary}</p>`:""}
    </li>
  `).join("")}
      </ul>
    </div>
  `}function renderKeyInsights(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Insights from Evidence</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>`<li class="leading-relaxed">${n}</li>`).join("")}
      </ul>
    </div>
  `}function renderIndustryCompanyAttribution(e){if(!e||!e.industry_aligned_signals&&!e.company_specific_signals)return"";let t=`
        <div class="space-y-4">
            <h3 class="text-xl font-semibold text-text-primary mb-2">Industry vs Company Attribution</h3>
    `;return e.industry_aligned_signals&&e.industry_aligned_signals.length>0&&(t+=`
            <div class="card p-4 bg-dark-elevated rounded-lg">
                <h4 class="font-semibold text-text-primary mb-2">Industry-Aligned Signals</h4>
                <ul class="list-disc list-inside space-y-1 text-text-secondary">
                    ${e.industry_aligned_signals.map(n=>`<li><span class="font-medium text-text-primary">${escapeHtml(n.metric_name||"Unknown")}</span>: ${escapeHtml(n.attribution_explanation||"")}</li>`).join("")}
                </ul>
            </div>
        `),e.company_specific_signals&&e.company_specific_signals.length>0&&(t+=`
            <div class="card p-4 bg-dark-elevated rounded-lg">
                <h4 class="font-semibold text-text-primary mb-2">Company-Specific Signals</h4>
                <ul class="list-disc list-inside space-y-1 text-text-secondary">
                    ${e.company_specific_signals.map(n=>`<li><span class="font-medium text-text-primary">${escapeHtml(n.metric_name||"Unknown")}</span>: ${escapeHtml(n.attribution_explanation||"")}</li>`).join("")}
                </ul>
            </div>
        `),t+="</div>",t}function renderSignalAlignment(e){if(!e)return"";let t=`
    <div id="section-alignment" class="analysis-section feature-reveal">
      ${createSectionHeader("\u2696\uFE0F","Signal Alignment","Intermediate")}
      ${createSectionRole("This section synthesizes the fundamental and technical signals to identify areas of confirmation or conflict.")}
    `,n=`
    <div class="space-y-6">
      ${renderAlignmentSummary(e)}
      ${renderDominantSignals(e.dominant_signals)}
      ${renderConflictingSignals(e.conflicting_signals)}
    </div>
  `;return t+=createCard(n),t+="</div>",t}function renderAlignmentSummary(e){return e?`
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Overall Signal Alignment</h3>
      <p class="text-lg font-bold ${getSentimentClass(e.alignment_classification)} mb-2">${formatAlignmentClassification(e.alignment_classification)}</p>
      <p class="text-text-secondary">${escapeHtml(e.alignment_summary)}</p>
    </div>
  `:""}function renderDominantSignals(e){return!e||e.length===0?"":`
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Dominant Signals</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>{const s=n.reasoning||n.interpretation||"";return`
    <li class="leading-relaxed">
      <span class="font-medium text-text-primary">${escapeHtml(n.metric_name)}:</span> ${escapeHtml(s)}
    </li>
  `}).join("")}
      </ul>
    </div>
  `}function renderConflictingSignals(e){return!e||e.length===0?"":`
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Conflicting Signals</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>{const s=n.reasoning||n.interpretation||"";return`
    <li class="leading-relaxed">
      <span class="font-medium text-text-primary">${escapeHtml(n.metric_name)}:</span> ${escapeHtml(s)}
    </li>
  `}).join("")}
      </ul>
    </div>
  `}function renderAlignmentInsights(e){return!e||e.length===0?"":`
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Alignment Insights</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>`<li class="leading-relaxed">${n}</li>`).join("")}
      </ul>
    </div>
  `}function renderInvestmentJudgement(e){if(!e)return"";let t=`
    <div id="section-judgment" class="analysis-section feature-reveal">
      ${createSectionHeader("\u{1F9E0}","Investment Judgement","Advanced")}
      ${createSectionRole("This is the final synthesis, where you form a view based on the evidence, considering the alignment of signals and the overall context.")}
    `,n=`
    <div class="space-y-6">
      ${renderJudgementStatement(e.judgement_statement)}
      ${renderKeyFactors(e.key_factors)}
      ${renderRiskFactors(e.risk_factors)}
      ${renderFurtherConsiderations(e.further_considerations)}
    </div>
  `;return t+=createCard(n),t+="</div>",t}function renderJudgementStatement(e){return e?`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Final Investment Judgement</h3>
      <blockquote class="border-l-4 border-accent-judgment pl-4 text-text-secondary italic">
        "${e}"
      </blockquote>
    </div>
  `:""}function renderKeyFactors(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Factors Supporting Judgement</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>`<li class="leading-relaxed">${n}</li>`).join("")}
      </ul>
    </div>
  `}function renderRiskFactors(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Risk Factors</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>`<li class="leading-relaxed">${n}</li>`).join("")}
      </ul>
    </div>
  `}function renderFurtherConsiderations(e){return!e||e.length===0?"":`
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Further Considerations</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${e.map(n=>`<li class="leading-relaxed">${n}</li>`).join("")}
      </ul>
    </div>
  `}function renderCompletionMessage(e){if(!e)return"";const t=`
    <p class="text-text-primary text-lg mb-2"><strong>Analysis Complete!</strong></p>
    <p class="text-text-secondary">You've reached the end of the current analysis journey for ${escapeHtml(e.ticker)}.</p>
    <p class="text-text-secondary mt-2">Remember to use your own judgement and conduct further research before making any investment decisions.</p>
  `;return`
    <div id="section-completion" class="analysis-section feature-reveal mt-8">
      ${createCard(t,null,"bg-dark-surface border border-accent-fundamental")}
    </div>
  `}let currentView=null,analysisData=null,isSpeedMode=!1;function setSpeedMode(e){isSpeedMode=e;const t=document.getElementById("responseArea");t&&(isSpeedMode?t.classList.add("speed-mode"):t.classList.remove("speed-mode")),analysisData&&renderResults(analysisData)}function renderResults(e){analysisData=e;const t=getAvailableJourneySections(e);!currentView&&t.length>0&&(currentView=t[0].id);const n=document.getElementById("responseArea");let s="";s+=createCard(`<p class="timestamp-text mt-2">Analysis completed at ${formatTimestamp(e.analysis_timestamp)}</p>`,`<h4 class="text-3xl font-bold text-text-primary">${escapeHtml(e.ticker||"Stock Analysis")}</h4>`),s+=renderAnalysisJourneyOverview(e,t),Array.isArray(e.warnings)&&e.warnings.length>0&&(s+=renderAnalysisWarnings(e.warnings)),Array.isArray(e.comparison_summary)&&e.comparison_summary.length>0&&(s+=renderComparisonSummary(e)),s+=renderSectionNavigator(e);let i="";currentView==="section-industry"&&e.industry_context?(i+='<div class="stagger-enter delay-1 glow-box glow-industry">',i+=renderIndustryContext(e.industry_context),e.fundamental_analysis&&(i+=renderIndustryToFundamentalBridge(e.industry_context,e.fundamental_analysis)),i+="</div>"):currentView==="section-fundamental"&&e.fundamental_analysis?(i+='<div class="stagger-enter delay-1 glow-box glow-fundamental">',i+=renderFundamentalAnalysis(e.fundamental_analysis),i+=createCard('<span class="boundary-reminder-icon">\u2139\uFE0F</span> <strong>Remember:</strong> This analysis describes metrics and patterns. It does not recommend buying, selling, or holding.',null,"mb-6 border-l-4 border-status-warning bg-status-warning-bg"),i+="</div>"):currentView==="section-attribution"&&e.insight_attribution?(i+='<div class="stagger-enter delay-1 glow-box glow-judgment">',i+=renderAttribution(e.insight_attribution),e.industry_company_attribution&&(i+=renderIndustryCompanyAttribution(e.industry_company_attribution)),i+="</div>"):currentView==="section-affairs"&&e.current_affairs_context?(i+='<div class="stagger-enter delay-1 glow-box glow-context">',i+=renderCurrentAffairsContext(e.current_affairs_context),i+=renderCurrentAffairsToAnalysisBridge(e.current_affairs_context,e),i+="</div>"):currentView==="section-technical"&&e.technical_analysis?(i+='<div class="stagger-enter delay-1 glow-box glow-technical">',i+=renderTechnicalAnalysis(e.technical_analysis),i+=createCard('<span class="boundary-reminder-icon">\u2139\uFE0F</span> <strong>Remember:</strong> Technical indicators show price patterns, not future predictions. No signal guarantees outcomes.',null,"mb-6 border-l-4 border-status-warning bg-status-warning-bg"),i+="</div>"):currentView==="section-alignment"&&e.signal_alignment?(i+='<div class="stagger-enter delay-1 glow-box glow-judgment">',i+=renderSignalAlignment(e.signal_alignment),i+="</div>"):currentView==="section-judgment"&&(i+='<div class="stagger-enter delay-1 glow-box glow-judgment">',(e.fundamental_analysis||e.technical_analysis||e.signal_alignment)&&(i+=renderInvestmentJudgement(e.judgement_data)),(e.fundamental_analysis||e.technical_analysis||e.signal_alignment)&&(i+=renderCompletionMessage(e)),i+="</div>"),s+=i,t.length===0&&(s+=createCard('<p class="warning-text">No analysis results available. Please select at least one analysis type.</p>',null,"mb-6 border-2 border-status-warning bg-status-warning-bg text-center")),n.innerHTML=s,window.bindMagicTooltips&&setTimeout(window.bindMagicTooltips,100)}function getAvailableJourneySections(e){const t=[],n=(s,i,o,a="ready",r="")=>{t.push({id:s,label:i,icon:o,status:a,note:r})};if(e.industry_context&&n("section-industry","Industry","\u{1F3ED}","ready","Context layer"),e.fundamental_analysis){const s=Array.isArray(e.fundamental_analysis.metric_results)?e.fundamental_analysis.metric_results.length:0;n("section-fundamental","Fundamentals","\u{1F4CA}",s>0?"ready":"partial",s>0?`${s} signals`:"Limited data")}if(e.insight_attribution&&n("section-attribution","Evidence trail","\u{1F3AF}","ready","Driver trail"),e.current_affairs_context&&n("section-affairs","Context","\u{1F4F0}","ready","Bounded context"),e.technical_analysis){const s=Array.isArray(e.technical_analysis.metric_results)?e.technical_analysis.metric_results.length:0;n("section-technical","Technical","\u{1F4C8}",s>0?"ready":"partial",s>0?`${s} signals`:"Limited data")}return e.signal_alignment&&n("section-alignment","Alignment","\u2696\uFE0F","ready","Synthesis"),(e.fundamental_analysis||e.technical_analysis||e.signal_alignment)&&n("section-judgment","Judgment","\u270D\uFE0F","ready","Reflection"),t}function getLearningModeLabel(e){const t=(e||"guided").toLowerCase();return{quick:"Quick Overview",guided:"Guided Analysis",deep:"Deep Dive"}[t]||"Guided Analysis"}function getSectionStatusTone(e){return{ready:"success",partial:"warning",current:"info",upcoming:"neutral"}[e]||"neutral"}function renderAnalysisJourneyOverview(e,t){if(!t.length)return"";const n=Math.max(t.findIndex(r=>r.id===currentView),0),s=Math.max(n,0),i=getLearningModeLabel(e.learning_mode),o=t.length;let a='<div class="analysis-journey-overview card mb-6">';return a+='<div class="card-body">',a+='<div class="analysis-journey-topline">',a+="<div>",a+='<p class="analysis-journey-kicker">Learning Flow</p>',a+='<h3 class="analysis-journey-title">Explore, compare, then reflect</h3>',a+='<p class="analysis-journey-copy">The analysis remains explainable and non-advisory. This panel shows where you are in the learning path.</p>',a+="</div>",a+='<div class="analysis-journey-badges">',a+=createModeBadge(e.learning_mode),a+=createStatusBadge(e.analysis_status==="partial"?"Partial results":"Complete results",e.analysis_status==="partial"?"warning":"success"),a+=createStatusBadge(`${o} sections`,"neutral"),a+=createStatusBadge(`${s+1}/${o||1} in view`,"info"),a+="</div>",a+="</div>",a+='<div class="analysis-journey-banner">',a+='<span class="boundary-reminder-icon">\u2139\uFE0F</span>',a+="<strong>Boundary:</strong> This workspace explains patterns and context. It does not make recommendations or predictions.",a+="</div>",a+='<div class="analysis-journey-rail">',t.forEach((r,l)=>{const c=l<n?"completed":l===n?"current":"upcoming";a+=`<div class="analysis-step analysis-step-${c}">`,a+=`<div class="analysis-step-icon">${r.icon}</div>`,a+='<div class="analysis-step-body">',a+=`<div class="analysis-step-label">${escapeHtml(r.label)}</div>`,a+=`<div class="analysis-step-note">${escapeHtml(r.note||"Ready")}</div>`,a+=createStatusBadge(c==="current"?"Current":c==="completed"?"Done":"Next",getSectionStatusTone(c)),a+="</div></div>"}),a+="</div>",a+="</div></div>",a}function renderAnalysisWarnings(e){if(!e||e.length===0)return"";let t='<div class="analysis-warnings card mb-6">';return t+='<div class="card-header"><h5 class="card-title">Trust Notes</h5></div>',t+='<div class="card-body">',t+='<div class="analysis-warnings-banner">',t+='<span class="boundary-reminder-icon">\u26A0\uFE0F</span>',t+="<div>",t+="<strong>Some layers were incomplete.</strong>",t+='<p class="text-text-secondary text-sm mt-1">The analysis continues with whatever data is available, and this panel tells you what to treat cautiously.</p>',t+="</div></div>",t+='<ul class="analysis-warnings-list">',e.forEach(n=>{t+=`<li>${escapeHtml(n)}</li>`}),t+="</ul>",t+="</div></div>",t}function renderComparisonSummary(e){let t='<div class="analysis-comparison card mb-6">';return t+='<div class="card-header"><h5 class="card-title">What Changed Since Last Time</h5></div>',t+='<div class="card-body">',t+='<div class="analysis-comparison-banner">',t+='<span class="boundary-reminder-icon">\u{1F501}</span>',t+="<div>",t+="<strong>Revisit mode is active.</strong>",t+='<p class="text-text-secondary text-sm mt-1">This comparison highlights what changed since the previous run for this ticker.</p>',e.previous_analysis_timestamp&&(t+=`<p class="text-text-muted text-xs mt-1">Previous run: ${escapeHtml(formatTimestamp(e.previous_analysis_timestamp))}</p>`),t+="</div></div>",t+='<ul class="analysis-warnings-list">',e.comparison_summary.forEach(n=>{t+=`<li>${escapeHtml(n)}</li>`}),t+="</ul>",t+="</div></div>",t}function renderSectionNavigator(e){const t=getAvailableJourneySections(e);if(t.length===0)return"";let n='<div class="flex justify-between items-center mb-2 px-2">';return n+='<h3 class="text-lg font-bold text-text-primary">Analysis Sections</h3>',n+='<div class="speed-mode-controls flex bg-dark-surface border border-dark-border rounded-lg p-1 transition-all">',n+='<button id="story-mode-btn" class="px-3 py-1 rounded-md text-sm transition-colors '+(isSpeedMode?"text-text-muted hover:text-text-primary":"bg-status-info-bg text-info font-bold drop-shadow")+'" onclick="setSpeedMode(false)">\u{1F4D6} Story</button>',n+='<button id="speed-mode-btn" class="px-3 py-1 rounded-md text-sm transition-colors '+(isSpeedMode?"bg-status-warning-bg text-status-warning font-bold drop-shadow":"text-text-muted hover:text-text-primary")+'" onclick="setSpeedMode(true)">\u26A1 Speed</button>',n+="</div></div>",n+='<div class="section-navigator">',n+='<div class="nav-sections">',t.forEach(s=>{const i=currentView===s.id?"active":"";n+=`<button class="nav-section-btn ${i}" data-section="${s.id}" onclick="navigateToSection('${s.id}')" aria-label="Navigate to ${s.label}">`,n+=`${s.icon} ${s.label}`,n+=`<span class="nav-section-status">${escapeHtml(s.status==="partial"?"Limited":"Ready")}</span>`,n+="</button>"}),n+="</div>",n+="</div>",n}function navigateToSection(e){currentView=e,trackSectionVisit(e),document.querySelectorAll(".nav-section-btn").forEach(n=>{n.classList.remove("active")});const t=document.querySelector(`[data-section="${e}"]`);t&&t.classList.add("active"),analysisData&&renderResults(analysisData)}function trackSectionVisit(e){fetch("/api/track-section",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({section:e})}).catch(t=>console.log("Tracking error:",t))}function renderError(e){const t=document.getElementById("responseArea");t.innerHTML=createErrorMessage(e)}window.navigateToSection=navigateToSection,document.addEventListener("DOMContentLoaded",function(){const e=document.getElementById("analysisForm");e&&e.addEventListener("submit",handleFormSubmission)});function handleFormSubmission(e){e.preventDefault();const t=new FormData(this),n=document.getElementById("responseArea");typeof showLoadingState=="function"?showLoadingState():(n.innerHTML=createSkeletonLoader(),n.classList.add("show")),fetch("/run-analysis",{method:"POST",body:t}).then(s=>s.json()).then(s=>{if(s.status==="error"){typeof resetFormState=="function"&&resetFormState(),n.innerHTML="",renderError(s.message||"An error occurred during task creation");return}if(s.status==="success"){handleSuccessfulLoad(s,n);return}const i=s.task_id;pollTaskStatus(i,n)}).catch(s=>{console.error("Error:",s),typeof resetFormState=="function"&&resetFormState(),renderError("Network error: Unable to connect to the server. Please try again.")})}function pollTaskStatus(e,t){const n=setInterval(()=>{fetch(`/api/task-status/${e}`).then(s=>s.json()).then(s=>{const i=document.getElementById("loadingText");i&&s.message&&(i.textContent=s.message),s.state==="SUCCESS"?(clearInterval(n),handleSuccessfulLoad(s.result,t)):(s.state==="FAILURE"||s.state==="error")&&(clearInterval(n),typeof resetFormState=="function"&&resetFormState(),t.innerHTML="",renderError(s.message||"An error occurred during analysis"))}).catch(s=>{console.error("Polling error",s)})},1e3)}function handleSuccessfulLoad(e,t){if(typeof resetFormState=="function"&&resetFormState(),t.innerHTML="",e.status==="error"){renderError(e.message||"An error occurred during analysis");return}typeof createQuickSummary=="function"&&(t.innerHTML+=createQuickSummary(e)),renderResults(e),t.classList.add("show");const n=document.createElement("div");n.className="success-checkmark",n.innerHTML="\u2713",t.prepend(n),setTimeout(()=>n.remove(),2e3)}const RECENT_SEARCHES_KEY="equitylab_recent_searches",MAX_RECENT_SEARCHES=10;function getRecentSearches(){try{const e=localStorage.getItem(RECENT_SEARCHES_KEY);return e?JSON.parse(e):[]}catch(e){return console.error("Error loading recent searches:",e),[]}}function addRecentSearch(e){try{let t=getRecentSearches();t=t.filter(n=>n.toUpperCase()!==e.toUpperCase()),t.unshift(e.toUpperCase()),t=t.slice(0,MAX_RECENT_SEARCHES),localStorage.setItem(RECENT_SEARCHES_KEY,JSON.stringify(t))}catch(t){console.error("Error saving recent search:",t)}}function clearRecentSearches(){try{localStorage.removeItem(RECENT_SEARCHES_KEY),renderRecentSearches()}catch(e){console.error("Error clearing recent searches:",e)}}function renderRecentSearches(){const e=document.getElementById("recentSearchesContainer");if(!e)return;const t=getRecentSearches();if(t.length===0){e.innerHTML="",e.classList.add("hidden");return}let n='<div class="bg-dark-surface border border-dark-border rounded-lg p-4 mb-4">';n+='<div class="flex items-center justify-between mb-3">',n+='<h3 class="text-sm font-semibold text-text-primary">Recent Searches</h3>',n+='<button type="button" onclick="clearRecentSearches()" class="text-xs text-text-muted hover:text-text-primary transition-colors">Clear All</button>',n+="</div>",n+='<div class="flex flex-wrap gap-2">',t.forEach(s=>{n+=`<button type="button" onclick="fillTickerFromRecent('${s}')" class="px-3 py-1.5 bg-dark-elevated border border-dark-border rounded-md text-sm text-text-primary hover:bg-dark-hover hover:border-accent-fundamental transition-all">
            ${escapeHtml(s)}
        </button>`}),n+="</div></div>",e.innerHTML=n,e.classList.remove("hidden")}function fillTickerFromRecent(e){const t=document.getElementById("stock_ticker");t&&(t.value=e,t.focus(),validateTickerInput())}function validateTickerInput(){const e=document.getElementById("stock_ticker"),t=document.getElementById("tickerValidationFeedback");if(!e||!t)return;const n=e.value.trim().toUpperCase();if(n===""){t.innerHTML="",t.classList.add("hidden"),e.classList.remove("border-status-success","border-status-danger");return}const s=/^[A-Z0-9&]+\.(NS|BO)$/i.test(n),i=/\.(NS|BO)$/i.test(n);s?(t.innerHTML='<div class="flex items-center gap-2 text-status-success text-sm"><svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg><span>Valid ticker format</span></div>',t.classList.remove("hidden"),e.classList.remove("border-status-danger"),e.classList.add("border-status-success")):!i&&n.length>0?(t.innerHTML='<div class="flex items-center gap-2 text-status-warning text-sm"><svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/></svg><span>Add .NS for NSE or .BO for BSE (e.g., RELIANCE.NS)</span></div>',t.classList.remove("hidden"),e.classList.remove("border-status-success"),e.classList.add("border-status-danger")):(t.innerHTML='<div class="flex items-center gap-2 text-status-danger text-sm"><svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd"/></svg><span>Invalid ticker format</span></div>',t.classList.remove("hidden"),e.classList.remove("border-status-success"),e.classList.add("border-status-danger"))}function showLoadingState(){const e=document.getElementById("responseArea"),t=document.querySelector('button[type="submit"]');t&&(t.disabled=!0,t.innerHTML='<svg class="animate-spin h-5 w-5 mr-2 inline-block" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>Analyzing...'),e.innerHTML=`
        <div class="space-y-6 animate-pulse">
            <div class="card">
                <div class="card-body space-y-4">
                    <div class="h-8 bg-dark-hover rounded w-3/4"></div>
                    <div class="h-4 bg-dark-hover rounded w-2/5"></div>
                </div>
            </div>
            
            <div class="card">
                <div class="card-body">
                    <div class="h-12 bg-dark-hover rounded mb-4"></div>
                    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                        <div class="h-32 bg-dark-hover rounded"></div>
                        <div class="h-32 bg-dark-hover rounded"></div>
                        <div class="h-32 bg-dark-hover rounded"></div>
                    </div>
                </div>
            </div>
            
            <div class="card">
                <div class="card-body space-y-2">
                    <div class="h-4 bg-dark-hover rounded"></div>
                    <div class="h-4 bg-dark-hover rounded w-3/5"></div>
                    <div class="h-4 bg-dark-hover rounded w-4/5"></div>
                </div>
            </div>
            
            <div class="text-center text-text-muted py-8">
                <p class="text-lg mb-2">\u{1F50D} Analyzing stock data...</p>
                <p class="text-sm">This may take a few moments</p>
            </div>
        </div>
    `,e.classList.add("show")}function resetFormState(){const e=document.querySelector('button[type="submit"]');e&&(e.disabled=!1,e.innerHTML="Run Analysis")}function initializeFormEnhancements(){const e=document.getElementById("stock_ticker");e&&(e.addEventListener("input",validateTickerInput),e.addEventListener("blur",validateTickerInput),e.addEventListener("input",function(){this.value=this.value.toUpperCase()}),e.setAttribute("autocomplete","off"),e.setAttribute("spellcheck","false")),renderRecentSearches();const t=document.getElementById("analysisForm");t&&t.addEventListener("submit",function(n){const s=e.value.trim().toUpperCase();s&&addRecentSearch(s)})}document.readyState==="loading"?document.addEventListener("DOMContentLoaded",initializeFormEnhancements):initializeFormEnhancements();const collapsedSections=new Set;function createDisclosureSection(e,t,n,s=!1){const i=s&&!collapsedSections.has(n),o=`collapse-${n}-${Date.now()}`;return`
        <div class="collapsible-section" data-section-id="${n}">
            <button 
                class="collapsible-header" 
                onclick="toggleSection('${o}', '${n}')"
                aria-expanded="${i}"
                aria-controls="${o}"
            >
                <span class="collapsible-title">${e}</span>
                <svg class="collapsible-icon ${i?"rotate-180":""}" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                </svg>
            </button>
            <div 
                id="${o}" 
                class="collapsible-content ${i?"expanded":"collapsed"}"
                role="region"
            >
                ${t}
            </div>
        </div>
    `}function toggleSection(e,t){const n=document.getElementById(e),s=document.querySelector(`button[aria-controls="${e}"]`),i=s?.querySelector(".collapsible-icon");if(!n||!s)return;n.classList.contains("expanded")?(n.classList.remove("expanded"),n.classList.add("collapsed"),s.setAttribute("aria-expanded","false"),i?.classList.remove("rotate-180"),collapsedSections.add(t)):(n.classList.remove("collapsed"),n.classList.add("expanded"),s.setAttribute("aria-expanded","true"),i?.classList.add("rotate-180"),collapsedSections.delete(t))}function createQuickSummary(e){let t='<div class="card mb-6 bg-gradient-to-br from-dark-surface to-dark-elevated border-2 border-accent-fundamental">';t+='<div class="card-header">',t+='<h3 class="text-xl font-bold text-text-primary flex items-center gap-2">',t+='<svg class="w-6 h-6 text-accent-fundamental" fill="currentColor" viewBox="0 0 20 20"><path d="M9 2a1 1 0 000 2h2a1 1 0 100-2H9z"></path><path fill-rule="evenodd" d="M4 5a2 2 0 012-2 3 3 0 003 3h2a3 3 0 003-3 2 2 0 012 2v11a2 2 0 01-2 2H6a2 2 0 01-2-2V5zm3 4a1 1 0 000 2h.01a1 1 0 100-2H7zm3 0a1 1 0 000 2h3a1 1 0 100-2h-3zm-3 4a1 1 0 100 2h.01a1 1 0 100-2H7zm3 0a1 1 0 100 2h3a1 1 0 100-2h-3z" clip-rule="evenodd"></path></svg>',t+="Quick Summary",t+="</h3>",t+='<p class="text-text-secondary text-sm mt-1">Key highlights at a glance</p>',t+="</div>",t+='<div class="card-body">';const n=[];if(e.fundamental_analysis?.metrics){const s=e.fundamental_analysis.metrics,i=Object.entries(s).filter(([o,a])=>a.value!==null&&a.value!==void 0).sort((o,a)=>Math.abs(a[1].value)-Math.abs(o[1].value))[0];i&&n.push({icon:"\u{1F4CA}",label:"Top Fundamental Metric",value:`${formatLabel(i[0])}: ${i[1].value}`,color:"accent-fundamental"})}if(e.technical_analysis?.indicators){const s=e.technical_analysis.indicators.rsi;s&&n.push({icon:"\u{1F4C8}",label:"RSI Signal",value:`${s.value.toFixed(1)} (${s.signal})`,color:"accent-technical"})}if(e.signal_alignment){const s=e.signal_alignment.dominant_signal;s&&n.push({icon:"\u{1F3AF}",label:"Dominant Signal",value:s,color:"accent-judgment"})}return e.industry_context?.sector&&n.push({icon:"\u{1F3ED}",label:"Sector",value:e.industry_context.sector,color:"accent-industry"}),n.length>0?(t+='<div class="grid grid-cols-1 md:grid-cols-2 gap-4">',n.forEach(s=>{t+=`
                <div class="bg-dark-surface border border-dark-border rounded-lg p-4 hover:border-${s.color} transition-colors">
                    <div class="flex items-start gap-3">
                        <span class="text-2xl">${s.icon}</span>
                        <div class="flex-1">
                            <p class="text-text-muted text-xs mb-1">${s.label}</p>
                            <p class="text-text-primary font-semibold">${escapeHtml(String(s.value))}</p>
                        </div>
                    </div>
                </div>
            `}),t+="</div>"):t+='<p class="text-text-muted text-center py-4">No summary data available</p>',t+="</div></div>",t}function createExpandableDetail(e,t=500,n="detail"){if(e.replace(/<[^>]*>/g,"").length<=t)return e;const i=`expandable-${n}-${Date.now()}`,o=e.substring(0,t);return`
        <div class="expandable-detail">
            <div id="${i}-preview">
                ${o}...
            </div>
            <div id="${i}-full" class="hidden">
                ${e}
            </div>
            <button 
                class="show-more-btn mt-3" 
                onclick="toggleExpandable('${i}')"
                data-expanded="false"
            >
                <span class="show-more-text">Show More</span>
                <svg class="show-more-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                </svg>
            </button>
        </div>
    `}function toggleExpandable(e){const t=document.getElementById(`${e}-preview`),n=document.getElementById(`${e}-full`),s=document.querySelector(`button[onclick="toggleExpandable('${e}')"]`);if(!t||!n||!s)return;s.getAttribute("data-expanded")==="true"?(t.classList.remove("hidden"),n.classList.add("hidden"),s.setAttribute("data-expanded","false"),s.querySelector(".show-more-text").textContent="Show More",s.querySelector(".show-more-icon").style.transform="rotate(0deg)"):(t.classList.add("hidden"),n.classList.remove("hidden"),s.setAttribute("data-expanded","true"),s.querySelector(".show-more-text").textContent="Show Less",s.querySelector(".show-more-icon").style.transform="rotate(180deg)")}function collapseAllSections(){document.querySelectorAll(".collapsible-content.expanded").forEach(e=>{const t=document.querySelector(`button[aria-controls="${e.id}"]`),n=t?.querySelector(".collapsible-icon"),s=e.closest(".collapsible-section")?.getAttribute("data-section-id");e.classList.remove("expanded"),e.classList.add("collapsed"),t?.setAttribute("aria-expanded","false"),n?.classList.remove("rotate-180"),s&&collapsedSections.add(s)})}function expandAllSections(){document.querySelectorAll(".collapsible-content.collapsed").forEach(e=>{const t=document.querySelector(`button[aria-controls="${e.id}"]`),n=t?.querySelector(".collapsible-icon"),s=e.closest(".collapsible-section")?.getAttribute("data-section-id");e.classList.remove("collapsed"),e.classList.add("expanded"),t?.setAttribute("aria-expanded","true"),n?.classList.add("rotate-180"),s&&collapsedSections.delete(s)})}function addSectionControls(e){const t=document.getElementById(e);if(!t)return;const n=document.createElement("div");n.className="section-controls",n.innerHTML=`
        <div class="flex items-center justify-end gap-3 mb-4">
            <button onclick="expandAllSections()" class="text-sm text-accent-fundamental hover:text-blue-400 transition-colors flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4"></path>
                </svg>
                Expand All
            </button>
            <button onclick="collapseAllSections()" class="text-sm text-accent-fundamental hover:text-blue-400 transition-colors flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
                Collapse All
            </button>
        </div>
    `,t.insertBefore(n,t.firstChild)}const TOOLTIPS={ROE:"Return on Equity - Measures how efficiently a company uses shareholder equity to generate profit",RSI:"Relative Strength Index - Momentum indicator showing overbought (>70) or oversold (<30) conditions","Debt to Equity":"Financial leverage ratio - Higher values indicate more debt relative to equity","Revenue Growth":"Year-over-year percentage increase in company revenue","Moving Averages":"Price trend indicators - When price crosses above MA it may signal upward momentum","P/E Ratio":"Price-to-Earnings Ratio - Valuation metric comparing stock price to earnings per share",EPS:"Earnings Per Share - Company profit divided by number of outstanding shares","Market Cap":"Market Capitalization - Total value of all company shares (Price \xD7 Shares Outstanding)",Beta:"Volatility measure - Beta > 1 means more volatile than market, < 1 means less volatile","Dividend Yield":"Annual dividend payment as percentage of stock price",MACD:"Moving Average Convergence Divergence - Trend-following momentum indicator","Bollinger Bands":"Volatility bands around moving average - Price touching bands may signal reversal",Volume:"Number of shares traded - High volume confirms price movements","Support Level":"Price level where stock tends to stop falling and bounce back","Resistance Level":"Price level where stock tends to stop rising and reverse"};function initializeTooltips(){document.querySelectorAll(".card-body, .collapsible-content").forEach(e=>{addTooltipsToElement(e)})}function addTooltipsToElement(e){if(!e)return;const t=new RegExp(`\\b(${Object.keys(TOOLTIPS).join("|")})\\b`,"gi"),n=document.createTreeWalker(e,NodeFilter.SHOW_TEXT,null,!1),s=[];let i;for(;i=n.nextNode();)i.nodeValue.trim()&&t.test(i.nodeValue)&&s.push(i);s.forEach(o=>{const a=o.parentNode;if(a.classList.contains("tooltip-term"))return;const r=o.nodeValue.replace(t,l=>{const c=Object.keys(TOOLTIPS).find(d=>d.toLowerCase()===l.toLowerCase());return c?`<span class="tooltip-term" data-tooltip="${escapeHtml(TOOLTIPS[c])}">${l}</span>`:l});if(r!==o.nodeValue){const l=document.createElement("span");l.innerHTML=r,a.replaceChild(l,o)}}),e.querySelectorAll(".tooltip-term").forEach(o=>{o.addEventListener("mouseenter",showTooltip),o.addEventListener("mouseleave",hideTooltip),o.addEventListener("focus",showTooltip),o.addEventListener("blur",hideTooltip),o.setAttribute("tabindex","0"),o.setAttribute("role","button"),o.setAttribute("aria-label",`Definition: ${o.getAttribute("data-tooltip")}`)})}function showTooltip(e){const t=e.target,n=t.getAttribute("data-tooltip");hideTooltip();const s=document.createElement("div");s.className="custom-tooltip",s.id="active-tooltip",s.textContent=n,s.setAttribute("role","tooltip"),document.body.appendChild(s);const i=t.getBoundingClientRect(),o=s.getBoundingClientRect();let a=i.left+i.width/2-o.width/2,r=i.top-o.height-8;a<10&&(a=10),a+o.width>window.innerWidth-10&&(a=window.innerWidth-o.width-10),r<10&&(r=i.bottom+8,s.classList.add("below")),s.style.left=`${a}px`,s.style.top=`${r}px`,setTimeout(()=>s.classList.add("show"),10)}function hideTooltip(){const e=document.getElementById("active-tooltip");e&&(e.classList.remove("show"),setTimeout(()=>e.remove(),200))}function addCopyButtons(){[".summary-text",".insight-text",".key-takeaway",".recommendation-text","[data-copyable]"].forEach(t=>{document.querySelectorAll(t).forEach(n=>{if(n.querySelector(".copy-btn"))return;const s=document.createElement("button");s.className="copy-btn",s.innerHTML=`
                <svg class="copy-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"></path>
                </svg>
                <span class="copy-text">Copy</span>
            `,s.setAttribute("aria-label","Copy to clipboard"),s.onclick=()=>copyToClipboard(n,s),n.style.position="relative",n.appendChild(s)})})}async function copyToClipboard(e,t){const n=e.textContent.trim();try{await navigator.clipboard.writeText(n);const s=t.innerHTML;t.innerHTML=`
            <svg class="copy-icon success" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
            </svg>
            <span class="copy-text">Copied!</span>
        `,t.classList.add("success"),announceToScreenReader("Copied to clipboard"),setTimeout(()=>{t.innerHTML=s,t.classList.remove("success")},2e3)}catch(s){console.error("Failed to copy:",s),t.innerHTML=`
            <svg class="copy-icon error" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
            </svg>
            <span class="copy-text">Failed</span>
        `,t.classList.add("error"),setTimeout(()=>{t.innerHTML=originalHTML,t.classList.remove("error")},2e3)}}function addRealTimeFeedback(){const e=new MutationObserver(n=>{n.forEach(s=>{s.type==="childList"&&s.addedNodes.length>0&&s.addedNodes.forEach(i=>{i.nodeType===1&&(addTooltipsToElement(i),i.querySelector&&addCopyButtons())})})}),t=document.getElementById("responseArea");t&&e.observe(t,{childList:!0,subtree:!0})}function initializeInteractivity(){initializeTooltips(),addCopyButtons(),addRealTimeFeedback()}document.readyState==="loading"?document.addEventListener("DOMContentLoaded",initializeInteractivity):initializeInteractivity(),window.addEventListener("resultsRendered",()=>{setTimeout(initializeInteractivity,100)});function announceToScreenReader(e,t="polite"){let n=document.getElementById("sr-announcer");n||(n=document.createElement("div"),n.id="sr-announcer",n.className="sr-only",n.setAttribute("role","status"),n.setAttribute("aria-live",t),n.setAttribute("aria-atomic","true"),document.body.appendChild(n)),n.textContent="",setTimeout(()=>{n.textContent=e},100)}function enhanceAriaLabels(){document.querySelectorAll('input[type="checkbox"]').forEach(e=>{if(!e.getAttribute("aria-label")){const t=e.closest("label")?.textContent.trim()||"Option";e.setAttribute("aria-label",t)}}),document.querySelectorAll('input[type="range"]').forEach(e=>{if(!e.getAttribute("aria-label")){const t=e.name?e.name.replace(/_/g," "):"slider";e.setAttribute("aria-label",`${t}: ${e.value}`)}e.addEventListener("input",function(){const t=this.name?this.name.replace(/_/g," "):"slider";this.setAttribute("aria-label",`${t}: ${this.value}`)}),e.setAttribute("aria-valuemin",e.min),e.setAttribute("aria-valuemax",e.max),e.setAttribute("aria-valuenow",e.value),e.setAttribute("role","slider"),e.addEventListener("input",function(){this.setAttribute("aria-valuenow",this.value)})}),document.querySelectorAll("button:not([aria-label])").forEach(e=>{const t=e.textContent.trim();t&&t.length<50&&e.setAttribute("aria-label",t)}),document.querySelectorAll(".card").forEach((e,t)=>{e.getAttribute("role")||e.setAttribute("role","article");const n=e.querySelector("h1, h2, h3, h4, h5, h6");n&&!e.getAttribute("aria-labelledby")&&(n.id||(n.id=`card-heading-${t}`),e.setAttribute("aria-labelledby",n.id))})}function enhanceKeyboardNavigation(){if(!document.getElementById("skip-to-main")){const e=document.createElement("a");e.id="skip-to-main",e.href="#analysisForm",e.className="skip-link",e.textContent="Skip to main content",document.body.insertBefore(e,document.body.firstChild)}document.addEventListener("keydown",e=>{e.key==="Escape"&&(hideTooltip(),closeOnboarding(),document.querySelectorAll(".modal.show, .dropdown.open").forEach(t=>{t.classList.remove("show","open")}))}),document.addEventListener("keydown",e=>{e.key==="Tab"&&document.body.classList.add("keyboard-navigation")}),document.addEventListener("mousedown",()=>{document.body.classList.remove("keyboard-navigation")}),document.querySelectorAll('[role="group"], [role="radiogroup"]').forEach(e=>{const t=e.querySelectorAll('input[type="checkbox"], input[type="radio"]');t.forEach((n,s)=>{n.addEventListener("keydown",i=>{let o;i.key==="ArrowDown"||i.key==="ArrowRight"?(i.preventDefault(),o=(s+1)%t.length,t[o].focus()):(i.key==="ArrowUp"||i.key==="ArrowLeft")&&(i.preventDefault(),o=(s-1+t.length)%t.length,t[o].focus())})})})}function enhanceColorIndependence(){document.querySelectorAll(".trend-badge, .confidence-badge").forEach(e=>{const t=e.textContent.toLowerCase();if(t.includes("improving")||t.includes("positive")||t.includes("bullish")){if(!e.querySelector(".trend-icon")){const n=document.createElement("span");n.className="trend-icon",n.innerHTML="\u2197",n.setAttribute("aria-hidden","true"),e.prepend(n)}}else if(t.includes("declining")||t.includes("negative")||t.includes("bearish")){if(!e.querySelector(".trend-icon")){const n=document.createElement("span");n.className="trend-icon",n.innerHTML="\u2198",n.setAttribute("aria-hidden","true"),e.prepend(n)}}else if((t.includes("stable")||t.includes("neutral"))&&!e.querySelector(".trend-icon")){const n=document.createElement("span");n.className="trend-icon",n.innerHTML="\u2192",n.setAttribute("aria-hidden","true"),e.prepend(n)}t.includes("high")&&t.includes("confidence")?(e.style.borderStyle="solid",e.style.borderWidth="2px"):t.includes("low")&&t.includes("confidence")?(e.style.borderStyle="dashed",e.style.borderWidth="2px"):t.includes("medium")&&t.includes("confidence")&&(e.style.borderStyle="dotted",e.style.borderWidth="2px")}),document.querySelectorAll(".status-success, .status-danger, .status-warning").forEach(e=>{if(!e.querySelector(".status-icon")){const t=document.createElement("span");t.className="status-icon",t.setAttribute("aria-hidden","true"),e.classList.contains("status-success")?t.innerHTML="\u2713":e.classList.contains("status-danger")?t.innerHTML="\u2717":e.classList.contains("status-warning")&&(t.innerHTML="\u26A0"),e.prepend(t)}})}function addFocusTrap(e){const t=e.querySelectorAll('a[href], button:not([disabled]), textarea:not([disabled]), input:not([disabled]), select:not([disabled]), [tabindex]:not([tabindex="-1"])');if(t.length===0)return;const n=t[0],s=t[t.length-1];e.addEventListener("keydown",i=>{i.key==="Tab"&&(i.shiftKey?document.activeElement===n&&(i.preventDefault(),s.focus()):document.activeElement===s&&(i.preventDefault(),n.focus()))}),n.focus()}function initializeAccessibility(){if(enhanceAriaLabels(),enhanceKeyboardNavigation(),enhanceColorIndependence(),!document.getElementById("sr-announcer")){const n=document.createElement("div");n.id="sr-announcer",n.className="sr-only",n.setAttribute("role","status"),n.setAttribute("aria-live","polite"),n.setAttribute("aria-atomic","true"),document.body.appendChild(n)}const e=new MutationObserver(n=>{n.forEach(s=>{s.addedNodes.length>0&&s.addedNodes.forEach(i=>{i.nodeType===1&&i.classList?.contains("card")&&(enhanceAriaLabels(),enhanceColorIndependence())})})}),t=document.getElementById("responseArea");t&&e.observe(t,{childList:!0,subtree:!0})}window.announceToScreenReader=announceToScreenReader,window.addFocusTrap=addFocusTrap,window.initializeAccessibility=initializeAccessibility,document.readyState==="loading"?document.addEventListener("DOMContentLoaded",initializeAccessibility):initializeAccessibility();const ONBOARDING_KEY="equitylab_onboarding_complete",HELP_DISMISSED_KEY="equitylab_help_dismissed";function showOnboarding(){if(localStorage.getItem(ONBOARDING_KEY))return;const e=createOnboardingModal();document.body.appendChild(e),setTimeout(()=>e.classList.add("show"),10),addFocusTrap(e),announceToScreenReader("Welcome to EquityLab. Please review the introduction.")}function createOnboardingModal(){const e=document.createElement("div");return e.className="modal-overlay",e.id="onboarding-modal",e.setAttribute("role","dialog"),e.setAttribute("aria-labelledby","onboarding-title"),e.setAttribute("aria-modal","true"),e.innerHTML=`
        <div class="modal-content onboarding-content">
            <button class="modal-close" onclick="closeOnboarding(true)" aria-label="Close onboarding">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
            </button>
            
            <div class="onboarding-header">
                <h2 id="onboarding-title" class="text-3xl font-bold text-text-primary mb-2">
                    Welcome to EquityLab! \u{1F393}
                </h2>
                <p class="text-text-secondary">Your educational platform for transparent stock analysis</p>
            </div>
            
            <div class="onboarding-body">
                <div class="onboarding-step">
                    <div class="step-icon">\u{1F4CA}</div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">What is EquityLab?</h3>
                    <p class="text-text-secondary">
                        EquityLab helps you understand stock analysis through transparent, explainable insights. 
                        We show you <strong>how</strong> analysis works, not just what to do.
                    </p>
                </div>
                
                <div class="onboarding-step">
                    <div class="step-icon">\u{1F50D}</div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">How it works</h3>
                    <ol class="text-text-secondary space-y-2 ml-6">
                        <li><strong>1. Enter a ticker:</strong> Use NSE format (e.g., RELIANCE.NS)</li>
                        <li><strong>2. Choose analysis types:</strong> Select fundamental, technical, or industry analysis</li>
                        <li><strong>3. Review the evidence trail:</strong> Read the metric cards and supporting context</li>
                        <li><strong>4. Explore results:</strong> Get detailed explanations for every insight</li>
                    </ol>
                </div>
                
                <div class="onboarding-step">
                    <div class="step-icon">\u{1F4A1}</div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">Helpful Features</h3>
                    <ul class="text-text-secondary space-y-2">
                        <li><strong>Hover tooltips:</strong> Technical terms are underlined - hover for definitions</li>
                        <li><strong>Copy insights:</strong> Click copy buttons to save key findings</li>
                        <li><strong>Collapsible sections:</strong> Expand/collapse to focus on what matters</li>
                        <li><strong>Recent searches:</strong> Quick access to your previous analyses</li>
                    </ul>
                </div>
                
                <div class="onboarding-step bg-accent-fundamental bg-opacity-10 border border-accent-fundamental rounded-lg p-4">
                    <p class="text-text-primary">
                        <strong>\u26A0\uFE0F Important:</strong> EquityLab is for educational purposes only. 
                        This is not investment advice. Always do your own research before making investment decisions.
                    </p>
                </div>
            </div>
            
            <div class="onboarding-footer">
                <label class="flex items-center gap-2 text-text-secondary">
                    <input type="checkbox" id="dont-show-again" class="w-4 h-4">
                    <span>Don't show this again</span>
                </label>
                <button onclick="closeOnboarding()" class="btn btn-primary">
                    Get Started
                </button>
            </div>
        </div>
    `,e}function closeOnboarding(e=!1){const t=document.getElementById("onboarding-modal");if(!t)return;(document.getElementById("dont-show-again")?.checked||!e)&&localStorage.setItem(ONBOARDING_KEY,"true"),t.classList.remove("show"),setTimeout(()=>t.remove(),300),document.querySelector("input, button")?.focus()}function addContextualHelp(){[{selector:"#stock_ticker",title:"Stock Ticker Format",content:"Enter the NSE ticker symbol followed by .NS (e.g., RELIANCE.NS for Reliance Industries, TCS.NS for Tata Consultancy Services). For BSE stocks, use .BO suffix.",position:"right"},{selector:'[name="analysis_types"]',title:"Analysis Types",content:"<strong>Fundamental:</strong> Financial health metrics<br><strong>Technical:</strong> Price patterns and momentum<br><strong>Industry:</strong> Sector comparisons and context",position:"right"}].forEach(t=>{const n=document.querySelector(t.selector);if(!n)return;const s=n.closest(".form-group, div");if(!s||s.querySelector(".help-icon"))return;const i=document.createElement("button");if(i.className="help-icon",i.type="button",i.innerHTML=`
            <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="20" height="20">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
        `,i.setAttribute("aria-label",`Help: ${t.title}`),i.onclick=()=>showHelpPopover(i,t),n.tagName==="INPUT"){const o=s.querySelector("label");o&&!o.querySelector(".help-icon")&&(o.style.display="flex",o.style.alignItems="center",o.style.gap="0.5rem",o.appendChild(i))}else s.style.position="relative",i.style.position="absolute",i.style.top="0.5rem",i.style.right="0.5rem",s.appendChild(i)})}function showHelpPopover(e,t){document.querySelector(".help-popover")?.remove();const n=document.createElement("div");n.className="help-popover",n.setAttribute("role","tooltip"),n.innerHTML=`
        <div class="help-popover-header">
            <h4 class="font-semibold text-text-primary">${t.title}</h4>
            <button class="help-popover-close" onclick="this.closest('.help-popover').remove()" aria-label="Close help">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="16" height="16">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
            </button>
        </div>
        <div class="help-popover-body text-text-secondary">
            ${t.content}
        </div>
    `,document.body.appendChild(n);const s=e.getBoundingClientRect(),i=n.getBoundingClientRect();let o=s.right+10,a=s.top+s.height/2-i.height/2;o+i.width>window.innerWidth-10&&(o=s.left-i.width-10,n.classList.add("left")),a<10&&(a=10),a+i.height>window.innerHeight-10&&(a=window.innerHeight-i.height-10),n.style.left=`${o}px`,n.style.top=`${a}px`,setTimeout(()=>n.classList.add("show"),10),setTimeout(()=>{document.addEventListener("click",function r(l){!n.contains(l.target)&&l.target!==e&&(n.remove(),document.removeEventListener("click",r))})},100)}function enhanceAnalysisTypeDescriptions(){const e={fundamental:"Examines financial health through metrics like ROE, revenue growth, and debt ratios. Best for understanding company profitability and stability.",technical:"Analyzes price patterns, momentum indicators (RSI), and moving averages. Best for timing entry/exit points.",industry:"Compares company performance against sector peers and industry benchmarks. Best for context and competitive positioning."};document.querySelectorAll('[name="analysis_types"]').forEach(t=>{const n=t.value,s=e[n];if(s){const i=t.closest("label");if(!i.querySelector(".analysis-description")){const a=document.createElement("p");a.className="analysis-description text-text-muted text-xs mt-2 ml-12",a.textContent=s,i.appendChild(a)}}})}function enhanceQuizDiscoverability(){const e=document.getElementById("responseArea");if(!e)return;new MutationObserver(()=>{if(document.querySelector('[data-section-id="section-quiz"]')&&!document.getElementById("quiz-callout")){const s=document.createElement("div");s.id="quiz-callout",s.className="quiz-callout card mb-6 bg-gradient-to-r from-accent-judgment to-accent-fundamental",s.innerHTML=`
                <div class="card-body flex items-center justify-between">
                    <div>
                        <h3 class="text-xl font-bold text-white mb-1">\u{1F3AF} Test Your Understanding</h3>
                        <p class="text-white text-opacity-90">Answer questions to reinforce what you've learned</p>
                    </div>
                    <button onclick="document.querySelector('[data-section-id=\\"section-quiz\\"]')?.scrollIntoView({behavior: 'smooth'})" class="btn bg-white text-accent-judgment hover:bg-opacity-90">
                        Take Quiz
                    </button>
                </div>
            `,e.insertBefore(s,e.firstChild)}}).observe(e,{childList:!0,subtree:!0})}function addKeyboardShortcutsGuide(){const e=document.createElement("button");e.className="keyboard-shortcuts-trigger",e.innerHTML="\u2328\uFE0F",e.setAttribute("aria-label","Keyboard shortcuts"),e.title="Keyboard shortcuts",e.onclick=showKeyboardShortcuts,document.body.appendChild(e)}function showKeyboardShortcuts(){const e=document.createElement("div");e.className="modal-overlay",e.innerHTML=`
        <div class="modal-content">
            <div class="modal-header">
                <h3 class="text-2xl font-bold text-text-primary">Keyboard Shortcuts</h3>
                <button onclick="this.closest('.modal-overlay').remove()" class="modal-close" aria-label="Close">\xD7</button>
            </div>
            <div class="modal-body">
                <div class="shortcuts-list">
                    <div class="shortcut-item">
                        <kbd>Tab</kbd>
                        <span>Navigate between elements</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Enter</kbd>
                        <span>Activate buttons and links</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Space</kbd>
                        <span>Toggle checkboxes and expand sections</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Esc</kbd>
                        <span>Close modals and tooltips</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Arrow Keys</kbd>
                        <span>Navigate within groups</span>
                    </div>
                </div>
            </div>
        </div>
    `,document.body.appendChild(e),setTimeout(()=>e.classList.add("show"),10)}function initializeUserGuidance(){showOnboarding(),addContextualHelp(),enhanceAnalysisTypeDescriptions(),enhanceQuizDiscoverability(),addKeyboardShortcutsGuide()}window.showOnboarding=showOnboarding,window.closeOnboarding=closeOnboarding,window.showHelpPopover=showHelpPopover,window.showKeyboardShortcuts=showKeyboardShortcuts,window.initializeUserGuidance=initializeUserGuidance,document.readyState==="loading"?document.addEventListener("DOMContentLoaded",initializeUserGuidance):initializeUserGuidance();const isTouchDevice="ontouchstart"in window||navigator.maxTouchPoints>0;function initializeMobileDetection(){isTouchDevice&&document.body.classList.add("touch-device");const e=()=>{window.innerWidth<768?(document.body.classList.add("mobile-viewport"),document.body.classList.remove("desktop-viewport")):(document.body.classList.add("desktop-viewport"),document.body.classList.remove("mobile-viewport"))};e(),window.addEventListener("resize",e)}function enhanceTouchInteractions(){isTouchDevice&&(document.querySelectorAll(".collapsible-header, .show-more-btn, .copy-btn").forEach(e=>{e.classList.add("touch-target")}),document.querySelectorAll('button, .btn, [role="button"]').forEach(e=>{e.addEventListener("touchend",t=>{t.preventDefault(),e.click()},{passive:!1})}),window.innerWidth<768&&addSwipeNavigation())}function addSwipeNavigation(){const e=document.getElementById("responseArea");if(!e)return;let t=0,n=0;e.addEventListener("touchstart",i=>{t=i.changedTouches[0].screenX},{passive:!0}),e.addEventListener("touchend",i=>{n=i.changedTouches[0].screenX,s()},{passive:!0});function s(){const o=t-n;if(Math.abs(o)<50)return;const a=document.querySelector(".nav-section-btn.active");if(!a)return;const r=Array.from(document.querySelectorAll(".nav-section-btn")),l=r.indexOf(a);o>0&&l<r.length-1?r[l+1].click():o<0&&l>0&&r[l-1].click()}}function optimizeForMobile(){const e=document.querySelectorAll("img[data-src]"),t=new IntersectionObserver(n=>{n.forEach(s=>{if(s.isIntersecting){const i=s.target;i.src=i.dataset.src,i.removeAttribute("data-src"),t.unobserve(i)}})});e.forEach(n=>t.observe(n)),navigator.getBattery&&navigator.getBattery().then(n=>{!n.charging&&n.level<.2&&document.body.classList.add("reduce-motion")})}function addMobileNavigation(){if(window.innerWidth>=768)return;const e=document.querySelector(".section-navigator");e&&e.classList.add("mobile-sticky");const t=document.getElementById("responseArea");if(!(!t||t.children.length===0)&&!document.getElementById("mobile-nav")){const n=document.createElement("div");n.id="mobile-nav",n.className="mobile-bottom-nav",n.innerHTML=`
            <button class="mobile-nav-btn" onclick="window.scrollTo({top: 0, behavior: 'smooth'})" aria-label="Scroll to top">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path>
                </svg>
                <span>Top</span>
            </button>
            <button class="mobile-nav-btn" onclick="expandAllSections()" aria-label="Expand all sections">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4"></path>
                </svg>
                <span>Expand</span>
            </button>
            <button class="mobile-nav-btn" onclick="collapseAllSections()" aria-label="Collapse all sections">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
                <span>Collapse</span>
            </button>
        `,document.body.appendChild(n)}}function handleOrientationChange(){window.addEventListener("orientationchange",()=>{setTimeout(()=>{window.dispatchEvent(new Event("resize")),addMobileNavigation()},200)})}function addPullToRefreshIndicator(){if(!isTouchDevice||window.innerWidth>=768)return;let e=0,t=0;const n=80;document.addEventListener("touchstart",s=>{window.scrollY===0&&(e=s.touches[0].clientY)},{passive:!0}),document.addEventListener("touchmove",s=>{if(window.scrollY===0&&e>0){t=s.touches[0].clientY;const i=t-e;i>0&&i<n}},{passive:!0}),document.addEventListener("touchend",()=>{e=0,t=0},{passive:!0})}function initializeMobileEnhancements(){initializeMobileDetection(),enhanceTouchInteractions(),optimizeForMobile(),handleOrientationChange();const e=new MutationObserver(()=>{addMobileNavigation()}),t=document.getElementById("responseArea");t&&e.observe(t,{childList:!0})}document.readyState==="loading"?document.addEventListener("DOMContentLoaded",initializeMobileEnhancements):initializeMobileEnhancements(),document.addEventListener("DOMContentLoaded",()=>{const e=()=>{const s={root:null,rootMargin:"0px 0px -10% 0px",threshold:.1},i=new IntersectionObserver((o,a)=>{o.forEach(r=>{r.isIntersecting&&(r.target.classList.remove("scrollytelling-hidden"),r.target.classList.add("scrollytelling-visible"),a.unobserve(r.target))})},s);document.querySelectorAll(".analyst-thinking-box, .why-matters-box, .sectional-overview").forEach(o=>{o.classList.contains("scrollytelling-visible")||(o.classList.add("scrollytelling-hidden"),i.observe(o))})},t={"P/E":"Price-to-Earnings: How much you pay for \u20B91 of the company's profit. Lower is usually cheaper.",ROE:"Return on Equity: The profit a company makes with the money shareholders invested. Higher is better.","Debt to Equity":"Shows how much the company relies on borrowed money vs. its own money. High debt = higher risk.",RSI:"Relative Strength Index: A speed gauge for stock prices (0-100). >70 means it might be overpriced, <30 means undervalued.","Moving Average":"The average price of the stock over the last X days. Smooths out daily noise to show the real trend.","Current Ratio":"Can the company pay its short-term bills? (Assets / Liabilities). >1.5 is usually safe.",FCF:"Free Cash Flow: The actual cash left over after the business pays for its operations and investments.","Revenue Growth":"How fast the company's sales are increasing year over year.","Golden Cross":"When the short-term 50-day average crosses ABOVE the long-term 200-day average. Very bullish.","Death Cross":"When the 50-day average crosses BELOW the 200-day average. Very bearish."},n=s=>{if(!s)return;s.querySelectorAll(".metric-explanation p, .analyst-thinking-box p, .why-matters-box p, .summary-narrative p, .detail-paragraph").forEach(a=>{if(a.hasAttribute("data-glossary-processed"))return;a.setAttribute("data-glossary-processed","true");let r=a.innerHTML;for(const[l,c]of Object.entries(t)){const d=new RegExp(`\\b(${l.replace(/[-/\\^$*+?.()|[\]{}]/g,"\\$&")})\\b(?![^<]*>)`,"g");r=r.replace(d,`<span class="glossary-term" tabindex="0">$1<div class="glossary-tooltip-overlay">${c}</div></span>`)}a.innerHTML=r})};if(typeof window.renderResults=="function"){const s=window.renderResults;window.renderResults=function(i){s.apply(this,arguments),setTimeout(()=>{e(),n(document.getElementById("responseArea"))},50)}}e(),n(document.body)});
