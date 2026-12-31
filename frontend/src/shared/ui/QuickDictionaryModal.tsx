import { useEffect, useRef, useState } from "react";
import { BookOpen, Search, Volume2, X } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import { speakEnglish } from "@/shared/lib/tts";
import type { PaginatedResponse } from "@/shared/types/api";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Input } from "@/shared/ui/Input";

interface QuickEntry {
  id: string;
  lemma: string;
  pronunciations: { id: string; accent: string; ipa: string }[];
  primary_sense: {
    id: string;
    part_of_speech: string;
    gloss_vi: string;
    definition_en: string;
    level_code: string | null;
  } | null;
}

interface QuickDictionaryModalProps {
  open: boolean;
  initialQuery?: string;
  onClose: () => void;
}

export function QuickDictionaryModal({ open, initialQuery = "", onClose }: QuickDictionaryModalProps) {
  const { uiLanguage } = useAuth();
  const isVi = uiLanguage === "vi";
  const [query, setQuery] = useState(initialQuery);
  const [results, setResults] = useState<QuickEntry[]>([]);
  const [loading, setLoading] = useState(false);
  const inputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    if (open) {
      setQuery(initialQuery);
      setTimeout(() => inputRef.current?.focus(), 40);
    }
  }, [open, initialQuery]);

  useEffect(() => {
    if (!open) return;
    const trimmed = query.trim();
    const timer = window.setTimeout(() => {
      if (!trimmed) {
        setResults([]);
        return;
      }
      setLoading(true);
      const qs = new URLSearchParams({ q: trimmed, page: "1", page_size: "12" });
      void apiRequest<PaginatedResponse<QuickEntry>>(`/vocabulary/entries/?${qs.toString()}`)
        .then((res) => setResults(res.results))
        .catch(() => setResults([]))
        .finally(() => setLoading(false));
    }, 200);
    return () => window.clearTimeout(timer);
  }, [open, query]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [open, onClose]);

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center bg-slate-900/50 backdrop-blur-xs p-4 pt-12 sm:pt-20"
      role="dialog"
      aria-modal="true"
      aria-label={isVi ? "Tra từ điển nhanh" : "Quick Dictionary Lookup"}
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="w-full max-w-xl rounded-2xl border border-slate-200 bg-white shadow-2xl overflow-hidden flex flex-col max-h-[80vh]">
        <div className="flex items-center gap-2 border-b border-slate-200 px-4 py-3">
          <Search className="h-4 w-4 text-teal-700 shrink-0" aria-hidden="true" />
          <Input
            ref={inputRef}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder={
              isVi
                ? "Nhập từ tiếng Anh hoặc nghĩa tiếng Việt (8.739 mục từ)..."
                : "Search English word or Vietnamese gloss (8,739 entries)..."
            }
            className="border-0 shadow-none focus-visible:ring-0 px-1"
          />
          <Button variant="ghost" size="sm" onClick={onClose} aria-label="Close dictionary">
            <X className="h-4 w-4" />
          </Button>
        </div>

        <div className="overflow-y-auto p-3 space-y-2">
          {!query.trim() ? (
            <div className="py-8 text-center text-sm text-slate-500 space-y-1">
              <BookOpen className="h-8 w-8 mx-auto text-teal-600/60" aria-hidden="true" />
              <p>
                {isVi
                  ? "Gõ từ bất kỳ để tra nhanh phiên âm IPA, phát âm US/UK và nghĩa song ngữ."
                  : "Type any word for instant IPA, US/UK pronunciation, and bilingual meanings."}
              </p>
            </div>
          ) : loading ? (
            <p className="py-6 text-center text-sm text-slate-500">
              {isVi ? "Đang tìm..." : "Searching..."}
            </p>
          ) : results.length === 0 ? (
            <p className="py-6 text-center text-sm text-slate-500">
              {isVi ? "Không tìm thấy từ phù hợp." : "No matching lexical entries found."}
            </p>
          ) : (
            results.map((entry) => {
              const usIpa = entry.pronunciations.find((p) => p.accent === "en-US")?.ipa;
              const ukIpa = entry.pronunciations.find((p) => p.accent === "en-GB")?.ipa;
              return (
                <div
                  key={entry.id}
                  className="rounded-xl border border-slate-200 bg-slate-50/50 p-3 space-y-1.5"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-semibold text-base text-slate-900">{entry.lemma}</span>
                      {entry.primary_sense?.part_of_speech && (
                        <Badge tone="neutral">{entry.primary_sense.part_of_speech}</Badge>
                      )}
                      {entry.primary_sense?.level_code && (
                        <Badge tone="indigo">{entry.primary_sense.level_code}</Badge>
                      )}
                    </div>
                    <div className="flex items-center gap-1.5">
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => void speakEnglish(entry.lemma, "en-US", 0.9)}
                      >
                        <Volume2 className="h-3.5 w-3.5" aria-hidden="true" />
                        <span>US</span>
                      </Button>
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => void speakEnglish(entry.lemma, "en-GB", 0.9)}
                      >
                        <Volume2 className="h-3.5 w-3.5" aria-hidden="true" />
                        <span>UK</span>
                      </Button>
                    </div>
                  </div>
                  {(usIpa || ukIpa) && (
                    <p className="text-xs font-mono text-teal-700">
                      {usIpa ? `US ${usIpa}` : ""}
                      {usIpa && ukIpa ? " · " : ""}
                      {ukIpa ? `UK ${ukIpa}` : ""}
                    </p>
                  )}
                  {entry.primary_sense && (
                    <div className="text-sm">
                      <p className="font-medium text-slate-900">{entry.primary_sense.gloss_vi}</p>
                      <p className="text-xs text-slate-600 mt-0.5">
                        {entry.primary_sense.definition_en}
                      </p>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
}
