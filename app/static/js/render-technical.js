/**
 * EquityLab - Technical Analysis Renderers
 * Handles technical analysis section
 */

function renderTechnicalAnalysis(technicalData, learningMode = "guided") {
  if (!technicalData) return "";

  let html = `
    <div id="section-technical" class="analysis-section feature-reveal">
      ${createSectionHeader("📈", "Technical Analysis", "Intermediate")}
      ${createSectionRole(
        "This section analyzes the stock\'s price movements and patterns to identify potential trading opportunities."
      )}
  `;

  let analysisContent = `
    <div class="space-y-6">
      ${renderOverallTechnicalState(technicalData.summary)}
      ${renderTechnicalIndicators(technicalData.metric_results)}
    </div>
  `;

  html += createCard(analysisContent);
  html += `</div>`;
  return html;
}

function renderOverallTechnicalState(summary) {
  if (!summary) return "";

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Technical Overview</h3>
      <p class="text-text-secondary">${summary.overall_technical_state}</p>
      ${summary.trend_description ? `<p class="text-text-secondary mt-2">${summary.trend_description}</p>` : ''}
    </div>
  `;
}

function renderTechnicalIndicators(indicators) {
  if (!indicators || indicators.length === 0) return "";

  let tableRows = indicators
    .map((indicator) => {
      const regime = indicator.regime || "unavailable";
      return `
    <tr class="odd:bg-dark-surface even:bg-dark-hover">
      <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-text-primary">${formatTechnicalLabel(indicator.indicator_name || 'Unknown')}</td>
      <td class="px-6 py-4 whitespace-nowrap text-sm text-text-primary ${getSentimentClass(regime)}">${formatTechnicalValue(indicator.indicator_name, regime)}</td>
      <td class="px-6 py-4 text-sm text-text-secondary">${escapeHtml(indicator.explanation || '')}</td>
    </tr>
  `})
    .join("");

  return `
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
          <tbody class="bg-dark-surface divide-y divide-dark-border">${tableRows}</tbody>
        </table>
      </div>
    </div>
  `;
}

