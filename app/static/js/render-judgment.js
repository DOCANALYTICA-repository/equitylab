/**
 * EquityLab - Judgement and Alignment Renderers
 * Handles the final sections of the analysis report
 */

function renderSignalAlignment(alignmentData) {
  if (!alignmentData) return "";

  let html = `
    <div id="section-alignment" class="analysis-section feature-reveal">
      ${createSectionHeader("=", "Signal Alignment", "Intermediate")}
      ${createSectionRole(
        "This section synthesizes the fundamental and technical signals to identify areas of confirmation or conflict."
      )}
    </div>
  `;

  let analysisContent = `
    <div class="space-y-4">
      <p class="text-gray-400">Signal alignment content will be rendered here.</p>
    </div>
  `;

  html += createCard(analysisContent);
  return html;
}

function renderInvestmentJudgement(judgementData) {
  if (!judgementData) return "";

  let html = `
    <div id="section-judgment" class="analysis-section feature-reveal">
      ${createSectionHeader("?", "Investment Judgement", "Advanced")}
      ${createSectionRole(
        "This is the final synthesis, where you form a view based on the evidence, considering the alignment of signals and the overall context."
      )}
    </div>
  `;

  let analysisContent = `
    <div class="space-y-4">
      <p class="text-gray-400">Investment judgement content will be rendered here.</p>
    </div>
  `;

  html += createCard(analysisContent);
  return html;
}
