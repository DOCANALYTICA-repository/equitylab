/**
 * EquityLab - Judgement and Alignment Renderers
 * Handles the final sections of the analysis report
 */

function renderSignalAlignment(alignmentData) {
  if (!alignmentData) return "";

  let html = `
    <div id="section-alignment" class="analysis-section feature-reveal">
      ${createSectionHeader("⚖️", "Signal Alignment", "Intermediate")}
      ${createSectionRole(
        "This section synthesizes the fundamental and technical signals to identify areas of confirmation or conflict."
      )}
    `;

  let analysisContent = `
    <div class="space-y-6">
      ${renderAlignmentSummary(alignmentData.summary)}
      ${renderDominantSignals(alignmentData.dominant_signals)}
      ${renderConflictingSignals(alignmentData.conflicting_signals)}
      ${renderAlignmentInsights(alignmentData.alignment_insights)}
    </div>
  `;

  html += createCard(analysisContent);
  html += `</div>`; // Close the section-alignment div
  return html;
}

function renderAlignmentSummary(summary) {
  if (!summary) return "";

  const alignmentClass = getSentimentClass(summary.alignment_classification);

  return `
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Overall Signal Alignment</h3>
      <p class="text-lg font-bold ${alignmentClass} mb-2">${formatAlignmentClassification(summary.alignment_classification)}</p>
      <p class="text-text-secondary">${summary.explanation}</p>
    </div>
  `;
}

function renderDominantSignals(signals) {
  if (!signals || signals.length === 0) return "";

  let listItems = signals
    .map(
      (signal) => `
    <li class="leading-relaxed">
      <span class="font-medium text-text-primary">${signal.metric_name}:</span> ${signal.interpretation}
    </li>
  `
    )
    .join("");

  return `
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Dominant Signals</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderConflictingSignals(signals) {
  if (!signals || signals.length === 0) return "";

  let listItems = signals
    .map(
      (signal) => `
    <li class="leading-relaxed">
      <span class="font-medium text-text-primary">${signal.metric_name}:</span> ${signal.interpretation}
    </li>
  `
    )
    .join("");

  return `
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Conflicting Signals</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderAlignmentInsights(insights) {
  if (!insights || insights.length === 0) return "";

  let listItems = insights
    .map((insight) => `<li class="leading-relaxed">${insight}</li>`)
    .join("");

  return `
    <div class="card p-4 bg-dark-surface rounded-lg mb-4">
      <h3 class="text-xl font-semibold text-text-primary mb-2">Alignment Insights</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderInvestmentJudgement(judgementData) {
  if (!judgementData) return "";

  let html = `
    <div id="section-judgment" class="analysis-section feature-reveal">
      ${createSectionHeader("🧠", "Investment Judgement", "Advanced")}
      ${createSectionRole(
        "This is the final synthesis, where you form a view based on the evidence, considering the alignment of signals and the overall context."
      )}
    `;

  let analysisContent = `
    <div class="space-y-6">
      ${renderJudgementStatement(judgementData.judgement_statement)}
      ${renderKeyFactors(judgementData.key_factors)}
      ${renderRiskFactors(judgementData.risk_factors)}
      ${renderFurtherConsiderations(judgementData.further_considerations)}
    </div>
  `;

  html += createCard(analysisContent);
  html += `</div>`; // Close the section-judgment div
  return html;
}

function renderJudgementStatement(statement) {
  if (!statement) return "";

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Final Investment Judgement</h3>
      <blockquote class="border-l-4 border-accent-judgment pl-4 text-text-secondary italic">
        "${statement}"
      </blockquote>
    </div>
  `;
}

function renderKeyFactors(factors) {
  if (!factors || factors.length === 0) return "";

  let listItems = factors
    .map((factor) => `<li class="leading-relaxed">${factor}</li>`)
    .join("");

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Factors Supporting Judgement</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderRiskFactors(risks) {
  if (!risks || risks.length === 0) return "";

  let listItems = risks
    .map((risk) => `<li class="leading-relaxed">${risk}</li>`)
    .join("");

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Risk Factors</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderFurtherConsiderations(considerations) {
  if (!considerations || considerations.length === 0) return "";

  let listItems = considerations
    .map((c) => `<li class="leading-relaxed">${c}</li>`)
    .join("");

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Further Considerations</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}
