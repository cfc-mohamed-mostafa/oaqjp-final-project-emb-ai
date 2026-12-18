async function RunSentimentAnalysis() {
    const input = document.getElementById("textToAnalyze");
    const responseArea = document.getElementById("system_response");
    const button = document.getElementById("analyze-button");
    const query = new URLSearchParams({ textToAnalyze: input.value });

    button.disabled = true;
    responseArea.textContent = "Analyzing…";
    try {
        const response = await fetch(`/emotionDetector?${query}`);
        responseArea.textContent = await response.text();
    } catch {
        responseArea.textContent = "Emotion analysis is unavailable. Please try again later.";
    } finally {
        button.disabled = false;
    }
}
