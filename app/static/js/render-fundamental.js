/**
 * EquityLab - Fundamental Analysis Renderers
 * Handles fundamental analysis section
 */

function renderFundamentalAnalysis(fundamentalData, learningMode = "guided") {
  if (!fundamentalData) return "";

  let html = `
    <div id="section-fundamental" class="analysis-section feature-reveal">
      ${createSectionHeader("📊", "Fundamental Analysis", "Beginner")}
      ${createSectionRole(
        "This section analyzes the company's financial health and performance using key metrics."
      )}
  `;

  // Create a container for the analysis content
  let analysisContent = `
    <div class="space-y-6">
      ${renderMetricSummary(fundamentalData.summary)}
      ${renderKeyMetrics(fundamentalData.metric_results)}
    </div>
  `;

  html += createCard(analysisContent);
  html += `</div>`;
  return html;
}

function renderMetricSummary(summary) {
  if (!summary) return "";

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Fundamental Summary</h3>
      <p class="text-text-secondary">${summary.overall_fundamental_quality}</p>
    </div>
  `;
}

function renderKeyMetrics(metrics) {
  if (!metrics || metrics.length === 0) return "";

  let tableRows = metrics
    .map((metric) => {
      const val = metric.computed_value !== null && metric.computed_value !== undefined ? metric.computed_value : "N/A";
      const unit = escapeHtml(metric.unit || "");
      const trend = metric.trend_direction || "neutral";
      return `
    <tr class="odd:bg-dark-surface even:bg-dark-hover">
      <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-text-primary">${escapeHtml(metric.metric_name || 'Unknown')}</td>
      <td class="px-6 py-4 whitespace-nowrap text-sm text-text-primary ${getSentimentClass(trend)}">${val}${unit}</td>
      <td class="px-6 py-4 text-sm text-text-secondary">${escapeHtml(metric.explanation || '')}</td>
    </tr>
  `})
    .join("");

  return `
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
          <tbody class="bg-dark-surface divide-y divide-dark-border">${tableRows}</tbody>
        </table>
      </div>
    </div>
  `;
}

