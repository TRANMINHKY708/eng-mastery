import React from "react";
import ReactDOM from "react-dom/client";
import { Capacitor } from "@capacitor/core";
import { App } from "@/app/App";
import { initTheme } from "@/shared/lib/theme";
import "@/styles/index.css";

initTheme();

// Register lightweight PWA Service Worker on web browsers (skip inside native Capacitor WebView)
if (
  !Capacitor.isNativePlatform() &&
  typeof window !== "undefined" &&
  "serviceWorker" in navigator &&
  import.meta.env.PROD
) {
  window.addEventListener("load", () => {
    const base = import.meta.env.BASE_URL || "/";
    const swUrl = `${base.endsWith("/") ? base : `${base}/`}sw.js`;
    void navigator.serviceWorker.register(swUrl).catch(() => {});
  });
}

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
