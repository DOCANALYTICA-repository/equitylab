/**
 * EquityLab - Technical Analysis Renderers
 * Handles technical analysis section
 */

function renderTechnicalAnalysis(technicalData, learningMode = "guided") {
  if (!technicalData) return "";

  let html = `
    <div id="section-technical" class="analysis-section feature-reveal">
      ${createSectionHeader("~", "Technical Analysis", "Beginner")}
      ${createSectionRole(
        "This section analyzes the stock's price movements and patterns to identify potential trading opportunities."
      )}
    </div>
  `;

  // Create a container for the analysis content
  let analysisContent = `
    <div class="space-y-4">
      <p class="text-gray-400">Technical analysis content will be rendered here.</p>
    </div>
  `;

  html += createCard(analysisContent);
  return html;
}
