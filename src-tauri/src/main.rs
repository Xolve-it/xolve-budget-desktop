// Xolve Budget for Windows and Mac: the same planner as https://xolve-it.pages.dev/budget/,
// bundled so it works offline. Links to the rest of the Xolve site open in the person's browser.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    tauri::Builder::default()
        .plugin(tauri_plugin_opener::init())
        .run(tauri::generate_context!())
        .expect("error while running Xolve Budget");
}
