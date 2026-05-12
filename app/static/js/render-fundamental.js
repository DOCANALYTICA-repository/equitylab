/**
 * EquityLab - Fundamental Analysis Renderers
 * Handles fundamental analysis section
 */

function renderFundamentalAnalysis(fundamentalData, learningMode = "guided") {
  if (!fundamentalData) return "";

  let html = `
    <div id="section-fundamental" class="analysis-section feature-reveal">
      ${createSectionHeader("-", "Fundamental Analysis", "Beginner")}
      ${createSectionRole(
        "This section analyzes the company's financial health and performance using key metrics."
      )}
    </div>
  `;

  // Create a container for the analysis content
  let analysisContent = `
    <div class="space-y-4">
      ${renderMetricSummary(fundamentalData.metric_summary)}
      ${renderKeyMetrics(fundamentalData.key_metrics)}
      ${renderFinancialHealth(fundamentalData.financial_health)}
      ${renderManagementEffectiveness(fundamentalData.management_effectiveness)}
      ${renderValuation(fundamentalData.valuation)}
    </div>
  `;

  html += createCard(analysisContent);
  return html;
}

function renderMetricSummary(summary) {
  if (!summary) return "";

  return `
    <div class="p-4 bg-gray-800 rounded-lg">
      <h3 class="text-lg font-bold text-white mb-2">Metric Summary</h3>
      <p class="text-gray-400">${summary}</p>
    </div>
  `;
}

function renderKeyMetrics(metrics) {
  if (!metrics || metrics.length === 0) return "";

  let tableRows = metrics
    .map(
      (metric) => `
    <tr>
      <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-300">${metric.name}</td>
      <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-400">${metric.value}</td>
      <td class="px-6 py-4 text-sm text-gray-400">${metric.interpretation}</td>
    </tr>
  `
    )
    .join("");

  return `
    <div class="p-4 bg-gray-800 rounded-lg">
      <h3 class="text-lg font-bold text-white mb-2">Key Metrics</h3>
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-gray-700">
          <thead class="bg-gray-700">
            <tr>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">Metric</th>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">Value</th>
              <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">Interpretation</th>
            </tr>
          </thead>
          <tbody class="bg-gray-800 divide-y divide-gray-700">${tableRows}</tbody>
        </table>
      </div>
    </div>
  `;
}

function renderFinancialHealth(health) {
  if (!health) return "";

  return `
    <div class="p-4 bg-gray-800 rounded-lg">
      <h3 class="text-lg font-bold text-white mb-2">Financial Health</h3>
      <p class="text-gray-400">${health.summary}</p>
      <ul class="list-disc list-inside mt-2 text-gray-400">
        ${health.points.map((point) => `<li>${point}</li>`).join("")}
      </ul>
    </div>
  `;
}

function renderManagementEffectiveness(effectiveness) {
  if (!effectiveness) return "";

  return `
    <div class="p-4 bg-gray-800 rounded-lg">
      <h3 class="text-lg font-bold text-white mb-2">Management Effectiveness</h3>
      <p class="text-gray-400">${effectiveness.summary}</p>
      <ul class="list-disc list-inside mt-2 text-gray-400">
        ${effectiveness.points.map((point) => `<li>${point}</li>`).join("")}
      </ul>
    </div>
  `;
}

function renderValuation(valuation) {
  if (!valuation) return "";

  return `
    <div class="p-4 bg-gray-800 rounded-lg">
      <h3 class="text-lg font-bold text-white mb-2">Valuation</h3>
      <p class="text-gray-400">${valuation.summary}</p>
      <ul class="list-disc list-inside mt-2 text-gray-400">
        ${valuation.points.map((point) => `<li>${point}</li>`).join("")}
      </ul>
    </div>
  `;
}
