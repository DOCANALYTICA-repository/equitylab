/**
 * EquityLab - Attribution & Alignment Renderers
 * Handles insight attribution, signal alignment, and judgment workspace
 */

/**
 * Render Attribution section
 */
function renderAttribution(attribution) {
    if (!attribution) return "";

    let html = `
    <div id="section-attribution" class="analysis-section feature-reveal attribution-section">
      ${createSectionHeader("📖", "Evidence Trail", "Intermediate")}
      ${createSectionRole(
        "This section compiles the sources and insights that form the basis of the analysis."
      )}`;

    let analysisContent = `
    <div class="space-y-6">
      ${renderAttributionSummary(attribution.summary)}
      ${renderSources(attribution.sources)}
      ${renderKeyInsights(attribution.key_insights)}
      ${renderIndustryCompanyAttribution(attribution.industry_company_attribution)}
    </div>
    `;

    html += createCard(analysisContent);
    html += `</div>`; // Close the section-attribution div
    return html;
}

function renderAttributionSummary(summary) {
  if (!summary) return "";

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Attribution Summary</h3>
      <p class="text-text-secondary">${summary.overall_attribution_summary}</p>
    </div>
  `;
}

function renderSources(sources) {
  if (!sources || sources.length === 0) return "";

  let listItems = sources
    .map(
      (source) => `
    <li class="leading-relaxed group">
      ${source.source_url ? `<a href="${source.source_url}" target="_blank" rel="noopener noreferrer" class="text-blue-400 hover:text-blue-300 font-medium">` : 
      `<span class="text-text-primary">`}
        ${source.title || source.source_url || "Untitled Source"}
      ${source.source_url ? `</a>` : `</span>`}
      ${source.summary ? `<p class="text-sm text-text-secondary mt-1 ml-4">${source.summary}</p>` : ""}
    </li>
  `
    )
    .join("");

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Sources</h3>
      <ul class="list-disc list-inside space-y-2 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderKeyInsights(insights) {
  if (!insights || insights.length === 0) return "";

  let listItems = insights
    .map((insight) => `<li class="leading-relaxed">${insight}</li>`)
    .join("");

  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Key Insights from Evidence</h3>
      <ul class="list-disc list-inside space-y-1 text-text-secondary">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderIndustryCompanyAttribution(attributionData) {
    if (!attributionData || (!attributionData.industry_aligned_signals && !attributionData.company_specific_signals)) {
        return "";
    }

    let html = `
        <div class="space-y-4">
            <h3 class="text-xl font-semibold text-text-primary mb-2">Industry vs Company Attribution</h3>
    `;

    if (attributionData.industry_aligned_signals && attributionData.industry_aligned_signals.length > 0) {
        html += `
            <div class="card p-4 bg-dark-elevated rounded-lg">
                <h4 class="font-semibold text-text-primary mb-2">Industry-Aligned Signals</h4>
                <ul class="list-disc list-inside space-y-1 text-text-secondary">
                    ${attributionData.industry_aligned_signals.map(driver => `<li><span class="font-medium text-text-primary">${escapeHtml(driver.metric_name || 'Unknown')}</span>: ${escapeHtml(driver.attribution_explanation || '')}</li>`).join("")}
                </ul>
            </div>
        `;
    }

    if (attributionData.company_specific_signals && attributionData.company_specific_signals.length > 0) {
        html += `
            <div class="card p-4 bg-dark-elevated rounded-lg">
                <h4 class="font-semibold text-text-primary mb-2">Company-Specific Signals</h4>
                <ul class="list-disc list-inside space-y-1 text-text-secondary">
                    ${attributionData.company_specific_signals.map(signal => `<li><span class="font-medium text-text-primary">${escapeHtml(signal.metric_name || 'Unknown')}</span>: ${escapeHtml(signal.attribution_explanation || '')}</li>`).join("")}
                </ul>
            </div>
        `;
    }

    html += `</div>`;
    return html;
}

// Placeholder for renderCompanySpecificSignals if it's meant to be separate
// function renderCompanySpecificSignals(signals) {
//     if (!signals || signals.length === 0) return '';
//     return `<div>...</div>`;
// }

// These functions were previously in render-attribution.js but are now part of render-judgment.js
// function renderSignalAlignment(alignment) {
//     // ... (removed content)
// }

// function renderSignalItem(signal, type) {
//     // ... (removed content)
// }
