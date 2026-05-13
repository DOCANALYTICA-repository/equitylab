/**
 * EquityLab - Industry Context Renderers
 * Handles industry context section
 */

function renderIndustryContext(industryData, learningMode = "guided") {
  if (!industryData) return "";

  let html = `
    <div id="section-industry" class="analysis-section feature-reveal">
      ${createSectionHeader("🏭", "Industry Context", "Beginner")}
      ${createSectionRole(
        "This section provides context about typical industry norms and how this company compares."
      )}
  `;

  let analysisContent = `
    <div class="space-y-6">
      ${renderIndustryOverview(industryData)}
      ${renderIndustrySnapshot(industryData.industry_snapshot)}
      ${renderCompanyContext(industryData.company_context)}
    </div>
  `;

  html += createCard(analysisContent);
  html += `</div>`;
  return html;
}

function renderIndustryOverview(data) {
  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">${escapeHtml(data.sector || 'Unknown Sector')}</h3>
      <p class="text-text-secondary">${escapeHtml(data.sub_sector || 'Unknown Sub-sector')}</p>
    </div>
  `;
}

function renderIndustrySnapshot(snapshot) {
  if (!snapshot) return "";
  
  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-3">Industry Characteristics</h3>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        ${snapshot.cyclicality ? `
        <div class="bg-dark-surface p-4 rounded-lg border border-dark-border">
          <h4 class="font-medium text-text-primary mb-1">Cyclicality</h4>
          <p class="text-lg text-accent-industry font-semibold mb-1">${escapeHtml(snapshot.cyclicality.nature)}</p>
          <p class="text-sm text-text-secondary">${escapeHtml(snapshot.cyclicality.explanation)}</p>
        </div>` : ''}
        
        ${snapshot.capital_intensity ? `
        <div class="bg-dark-surface p-4 rounded-lg border border-dark-border">
          <h4 class="font-medium text-text-primary mb-1">Capital Intensity</h4>
          <p class="text-lg text-accent-industry font-semibold mb-1">${escapeHtml(snapshot.capital_intensity.level)}</p>
          <p class="text-sm text-text-secondary">${escapeHtml(snapshot.capital_intensity.explanation)}</p>
        </div>` : ''}
        
        ${snapshot.margin_profile ? `
        <div class="bg-dark-surface p-4 rounded-lg border border-dark-border md:col-span-2">
          <h4 class="font-medium text-text-primary mb-2">Typical Margin Profile</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <span class="text-text-secondary text-sm block">Gross Margin:</span>
              <span class="text-text-primary font-medium">${escapeHtml(snapshot.margin_profile.typical_gross_margin_range || 'N/A')}</span>
            </div>
            <div>
              <span class="text-text-secondary text-sm block">Operating Margin:</span>
              <span class="text-text-primary font-medium">${escapeHtml(snapshot.margin_profile.typical_operating_margin_range || 'N/A')}</span>
            </div>
          </div>
          ${snapshot.margin_profile.context ? `<p class="text-sm text-text-secondary mt-2">${escapeHtml(snapshot.margin_profile.context)}</p>` : ''}
        </div>` : ''}
      </div>
    </div>
  `;
}

function renderCompanyContext(context) {
  if (!context || !context.metrics || context.metrics.length === 0) return "";
  
  let listItems = context.metrics.map(metric => `
    <li class="leading-relaxed">
      <span class="font-medium text-text-primary">${escapeHtml(metric.metric_name)}:</span>
      <span class="text-text-secondary">${escapeHtml(metric.company_position)}</span>
    </li>
  `).join("");
  
  return `
    <div>
      <h3 class="text-xl font-semibold text-text-primary mb-2">Company vs Industry</h3>
      <ul class="list-disc list-inside space-y-2">
        ${listItems}
      </ul>
    </div>
  `;
}

function renderIndustryToFundamentalBridge(industryContext, fundamentalAnalysis) {
  return `
    <div class="cross-section-bridge mt-6 p-4 bg-dark-hover rounded-lg border-l-4 border-accent-industry">
      <div class="flex items-center gap-2 mb-2">
        <span class="text-xl">🌉</span>
        <h4 class="font-semibold text-text-primary">Bridge to Fundamentals</h4>
      </div>
      <p class="text-text-secondary">Keep these industry norms in mind as we analyze the company's specific fundamental metrics next.</p>
    </div>
  `;
}
