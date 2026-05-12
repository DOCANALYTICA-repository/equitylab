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
    </div>
  `;

  let analysisContent = `
    <div class="space-y-6">
      ${renderOverallTechnicalState(technicalData.summary)}
      ${createTechnicalChart(technicalData.chart_data)}
      ${renderTechnicalIndicators(technicalData.indicator_results)}
      ${renderKeyObservations(technicalData.key_observations)}
    </div>
  `;

  html += createCard(analysisContent);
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
    .map(
      (indicator) => `
    <tr class="odd:bg-dark-surface even:bg-dark-hover">
      <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-text-primary">${formatTechnicalLabel(indicator.indicator)}</td>
      <td class="px-6 py-4 whitespace-nowrap text-sm text-text-primary ${getSentimentClass(indicator.sentiment)}">${formatTechnicalValue(indicator.indicator, indicator.value)}</td>
      <td class="px-6 py-4 text-sm text-text-secondary">${indicator.interpretation}</td>
    </tr>
  `
    )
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

function renderKeyObservations(observations) {
  if (!observations || observations.length === 0) return "";

  let listItems = observations
    .map((obs) => `<li class="leading-relaxed">${obs}</li>`)
    .join("");

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Observations</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

// Placeholder for chart rendering function (implementation in components.js or a dedicated chart library)
function createTechnicalChart(chartData) {
    if (!chartData) return '';
    // In a real application, you would use a charting library (e.g., Chart.js, D3.js)
    // to render a dynamic chart here based on chartData.
    // For this exercise, we\'ll return a placeholder.
    return `
        <div class="bg-dark-hover p-4 rounded-lg flex items-center justify-center h-48 text-text-muted">
            [Technical Chart Placeholder - Data Points: ${chartData.labels ? chartData.labels.length : 0}]
        </div>
    `;
}
