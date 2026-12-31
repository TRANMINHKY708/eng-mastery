import { Capacitor } from "@capacitor/core";
import { TextToSpeech } from "@capacitor-community/text-to-speech";

export type EnglishAccent = "en-US" | "en-GB";

export function resolvePreferredAccent(
  variant?: string | null,
  fallback: EnglishAccent = "en-US"
): EnglishAccent {
  if (!variant) return fallback;
  const v = variant.toLowerCase();
  if (v.includes("gb") || v.includes("uk") || v.includes("british")) return "en-GB";
  if (v.includes("us") || v.includes("american")) return "en-US";
  return fallback;
}

export async function stopSpeaking(): Promise<void> {
  if (Capacitor.isNativePlatform()) {
    try {
      await TextToSpeech.stop();
    } catch {
      // Ignore stop errors
    }
  }
  if (typeof window !== "undefined" && "speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
}

export async function speakEnglish(
  text: string,
  accent: EnglishAccent = "en-US",
  rate = 0.92,
  onEnd?: () => void
): Promise<void> {
  const clean = text.trim();
  if (!clean) {
    onEnd?.();
    return;
  }

  if (Capacitor.isNativePlatform()) {
    try {
      await TextToSpeech.stop();
      await TextToSpeech.speak({
        text: clean,
        lang: accent,
        rate,
        pitch: 1.0,
        volume: 1.0,
        category: "ambient",
      });
      onEnd?.();
      return;
    } catch {
      // Fall through to Web Speech API if native TTS plugin is unavailable
    }
  }

  if (typeof window !== "undefined" && "speechSynthesis" in window) {
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(clean);
    utterance.lang = accent;
    utterance.rate = rate;
    utterance.onend = () => onEnd?.();
    utterance.onerror = () => onEnd?.();
    window.speechSynthesis.speak(utterance);
    return;
  }

  onEnd?.();
}
