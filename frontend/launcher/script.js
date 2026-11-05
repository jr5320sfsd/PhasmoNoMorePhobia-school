const launchButton = document.getElementById("launchButton");
const settingsButton = document.getElementById("settingsButton");
const viewMode = document.getElementById("viewMode");

let apiReady = false;

// Wait until Python's API is available.
window.addEventListener("pywebviewready", () => {
    apiReady = true;
    console.log("Python API connected!");
});

// Launch button
launchButton.addEventListener("click", async () => {
    if (!apiReady) return;

    try {
        await window.pywebview.api.launch_overlay();
    } catch (error) {
        console.error("Launch failed:", error);
    }
});

// Settings button
settingsButton.addEventListener("click", async () => {
    if (!apiReady) return;

    try {
        await window.pywebview.api.open_settings();
    } catch (error) {
        console.error("Settings failed:", error);
    }
});

// View mode dropdown
viewMode.addEventListener("change", async () => {
    if (!apiReady) return;

    try {
        await window.pywebview.api.change_view_mode(
            viewMode.value
        );
    } catch (error) {
        console.error("View mode change failed:", error);
    }
});