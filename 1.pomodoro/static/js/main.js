// Step 1: 静的骨格の配信確認用。動作ロジックは後続ステップで実装する。
document.addEventListener("DOMContentLoaded", () => {
  const root = document.querySelector(".page");
  if (root) {
    root.setAttribute("data-app-ready", "true");
  }
});
