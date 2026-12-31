import { useEffect, useState } from "react";
import { Volume2 } from "lucide-react";
import { apiRequest } from "@/shared/api/client";
import { speakEnglish } from "@/shared/lib/tts";
import type { PaginatedResponse } from "@/shared/types/api";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input, Select } from "@/shared/ui/Input";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface VocabEntrySummary {
  id: string;
  lemma: string;
  frequency_band: string;
  pronunciations: { id: string; accent: string; ipa: string }[];
  senses_count: number;
  primary_sense: {
    id: string;
    part_of_speech: string;
    gloss_vi: string;
    definition_en: string;
    level_code: string | null;
  } | null;
}

interface VocabEntryDetail extends VocabEntrySummary {
  source: string;
  license_type: string;
  word_family: { id: string; lemma: string; relation_type: string }[];
  senses: {
    id: string;
    sense_number: number;
    part_of_speech: string;
    definition_en: string;
    gloss_vi: string;
    level_code: string | null;
    topic_code: string | null;
    register: string;
    usage_note: string;
    examples: { id: string; sentence: string; translation_vi: string }[];
    collocations: { id: string; phrase: string; pattern: string; meaning: string }[];
    outgoing_relations: { id: string; relation_type: string; target_lemma: string; target_gloss_vi: string }[];
  }[];
}

interface FlashcardItem {
  sense_id: string;
  lemma: string;
  part_of_speech: string;
  ipa: string;
  level: string | null;
  gloss_vi: string;
  definition_en: string;
  example: string;
  example_vi: string;
  collocation: string;
  state: string;
}

const BANDS = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

function speak(text: string, accent: "en-US" | "en-GB" = "en-US") {
  void speakEnglish(text, accent, 0.92);
}

export function VocabularyPage() {
  const [tab, setTab] = useState<"browse" | "trainer">("browse");
  const [entries, setEntries] = useState<VocabEntrySummary[]>([]);
  const [totalEntries, setTotalEntries] = useState(0);
  const [page, setPage] = useState(1);
  const [hasNext, setHasNext] = useState(false);
  const [hasPrev, setHasPrev] = useState(false);
  const [selected, setSelected] = useState<VocabEntryDetail | null>(null);

  const [cards, setCards] = useState<FlashcardItem[]>([]);
  const [bandCounts, setBandCounts] = useState<Record<string, number>>({});
  const [totalInventory, setTotalInventory] = useState(0);
  const [cardIndex, setCardIndex] = useState(0);
  const [revealed, setRevealed] = useState(false);
  const [mode, setMode] = useState<"recognition" | "recall" | "spelling" | "cloze" | "collocation">("recall");
  const [spellingInput, setSpellingInput] = useState("");

  const [q, setQ] = useState("");
  const [level, setLevel] = useState("");
  const [pos, setPos] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);

  const loadData = async (targetPage = page) => {
    setLoading(true);
    setError(null);
    try {
      const qs = new URLSearchParams();
      qs.set("page", String(targetPage));
      qs.set("page_size", "30");
      if (q.trim()) qs.set("q", q.trim());
      if (level) qs.set("level", level);
      if (pos) qs.set("pos", pos);

      const rqs = new URLSearchParams();
      if (level) rqs.set("level", level);

      const [eRes, rRes] = await Promise.all([
        apiRequest<PaginatedResponse<VocabEntrySummary>>(`/vocabulary/entries/?${qs.toString()}`),
        apiRequest<{
          cards: FlashcardItem[];
          curated_inventory_count: number;
          band_counts?: Record<string, number>;
        }>(`/vocabulary/review/?${rqs.toString()}`),
      ]);
      setEntries(eRes.results);
      setTotalEntries(eRes.count);
      setHasNext(Boolean(eRes.next));
      setHasPrev(Boolean(eRes.previous));
      setCards(rRes.cards);
      setCardIndex(0);
      setRevealed(false);
      setTotalInventory(rRes.curated_inventory_count);
      if (rRes.band_counts) setBandCounts(rRes.band_counts);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load vocabulary.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadData(1);
    setPage(1);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [level, pos]);

  const openDetail = async (id: string) => {
    const detail = await apiRequest<VocabEntryDetail>(`/vocabulary/entries/${id}/`);
    setSelected(detail);
  };

  const answerCard = async (response: "again" | "hard" | "good" | "easy") => {
    const card = cards[cardIndex];
    if (!card) return;
    const res = await apiRequest<{ interval_days: number; state: string }>(
      `/vocabulary/review/${card.sense_id}/answer/`,
      { method: "POST", json: { mode, response } }
    );
    setStatusMsg(`Saved '${card.lemma}' (${mode}): next review in ${res.interval_days} day(s) [${res.state}].`);
    setRevealed(false);
    setSpellingInput("");
    setCardIndex((i) => i + 1);
  };

  const currentCard = cards[cardIndex];

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Vocabulary Knowledge Base (Pre-A1 → C2)</h1>
          <p className="text-sm text-slate-600 mt-1">
            <strong>{totalInventory}</strong> curated curriculum entries with US/UK IPA, audio preview, collocations, relations, and spaced flashcards.
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant={tab === "browse" ? "primary" : "outline"} onClick={() => setTab("browse")}>
            Dictionary ({totalEntries})
          </Button>
          <Button variant={tab === "trainer" ? "primary" : "outline"} onClick={() => setTab("trainer")}>
            Flashcard Trainer ({cards.length})
          </Button>
        </div>
      </div>

      {/* Band quick-filter pills with live counts */}
      <div className="flex flex-wrap gap-2">
        <Button
          size="sm"
          variant={level === "" ? "primary" : "outline"}
          onClick={() => setLevel("")}
        >
          All Bands ({totalInventory})
        </Button>
        {BANDS.map((b) => (
          <Button
            key={b}
            size="sm"
            variant={level === b ? "primary" : "outline"}
            onClick={() => setLevel(b)}
          >
            {b} {bandCounts[b] !== undefined ? `(${bandCounts[b]})` : ""}
          </Button>
        ))}
      </div>

      {statusMsg && <Alert tone="success">{statusMsg}</Alert>}
      {error && <ErrorState message={error} onRetry={() => void loadData(page)} />}

      {tab === "browse" ? (
        <>
          <div className="grid sm:grid-cols-4 gap-3">
            <Input
              className="sm:col-span-2"
              aria-label="Search vocabulary"
              placeholder="Search English word, Vietnamese meaning, or collocation..."
              value={q}
              onChange={(e) => setQ(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter") {
                  setPage(1);
                  void loadData(1);
                }
              }}
            />
            <Select aria-label="Filter part of speech" value={pos} onChange={(e) => setPos(e.target.value)}>
              <option value="">All Parts of Speech</option>
              <option value="noun">Noun</option>
              <option value="verb">Verb</option>
              <option value="adjective">Adjective</option>
              <option value="adverb">Adverb</option>
              <option value="number">Number</option>
              <option value="conjunction">Conjunction</option>
            </Select>
            <Button
              onClick={() => {
                setPage(1);
                void loadData(1);
              }}
            >
              Search
            </Button>
          </div>

          {loading ? (
            <LoadingState />
          ) : entries.length === 0 ? (
            <EmptyState title="No lexical entries found" description="Try another search term or clear filters." />
          ) : (
            <div className="grid lg:grid-cols-2 gap-4 items-start">
              <div className="space-y-2.5">
                {entries.map((entry) => (
                  <Card
                    key={entry.id}
                    className={`cursor-pointer transition-colors ${selected?.id === entry.id ? "border-teal-600 ring-1 ring-teal-500" : "hover:bg-slate-50"}`}
                    onClick={() => void openDetail(entry.id)}
                  >
                    <CardHeader className="py-3.5">
                      <div className="flex items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <CardTitle className="text-base">{entry.lemma}</CardTitle>
                          <button
                            type="button"
                            aria-label={`Pronounce ${entry.lemma}`}
                            onClick={(e) => {
                              e.stopPropagation();
                              speak(entry.lemma, "en-US");
                            }}
                            className="p-1 rounded hover:bg-teal-50 text-teal-700 cursor-pointer"
                          >
                            <Volume2 className="h-4 w-4" />
                          </button>
                        </div>
                        <div className="flex items-center gap-1.5">
                          {entry.primary_sense?.level_code && (
                            <Badge tone="indigo">{entry.primary_sense.level_code}</Badge>
                          )}
                          {entry.primary_sense?.part_of_speech && (
                            <Badge tone="neutral">{entry.primary_sense.part_of_speech}</Badge>
                          )}
                        </div>
                      </div>
                      <p className="text-xs text-teal-700 font-mono">
                        {entry.pronunciations.map((p) => `${p.accent}: ${p.ipa}`).join(" · ")}
                      </p>
                      {entry.primary_sense && (
                        <CardDescription className="line-clamp-1">
                          <strong>{entry.primary_sense.gloss_vi}</strong> — {entry.primary_sense.definition_en}
                        </CardDescription>
                      )}
                    </CardHeader>
                  </Card>
                ))}

                {/* Pagination */}
                <div className="flex items-center justify-between pt-2">
                  <Button
                    size="sm"
                    variant="outline"
                    disabled={!hasPrev}
                    onClick={() => {
                      const nextP = Math.max(1, page - 1);
                      setPage(nextP);
                      void loadData(nextP);
                    }}
                  >
                    ← Previous
                  </Button>
                  <span className="text-xs text-slate-600">
                    Page {page} · {totalEntries} total matches
                  </span>
                  <Button
                    size="sm"
                    variant="outline"
                    disabled={!hasNext}
                    onClick={() => {
                      const nextP = page + 1;
                      setPage(nextP);
                      void loadData(nextP);
                    }}
                  >
                    Next →
                  </Button>
                </div>
              </div>

              <div className="lg:sticky lg:top-6">
                {selected ? (
                  <Card>
                    <CardHeader>
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <CardTitle className="text-xl">{selected.lemma}</CardTitle>
                        <div className="flex gap-1.5">
                          <Button size="sm" variant="outline" onClick={() => speak(selected.lemma, "en-US")}>
                            <Volume2 className="h-3.5 w-3.5" /> US
                          </Button>
                          <Button size="sm" variant="outline" onClick={() => speak(selected.lemma, "en-GB")}>
                            <Volume2 className="h-3.5 w-3.5" /> UK
                          </Button>
                        </div>
                      </div>
                      <CardDescription>
                        {selected.pronunciations.map((p) => `${p.accent} ${p.ipa}`).join(" | ")} ·{" "}
                        {selected.frequency_band}
                      </CardDescription>
                    </CardHeader>
                    <CardContent className="space-y-4">
                      {selected.senses.map((s) => (
                        <div key={s.id} className="rounded-lg border border-slate-200 p-3.5 space-y-2">
                          <div className="flex flex-wrap items-center gap-1.5">
                            <Badge tone="teal">
                              #{s.sense_number} {s.part_of_speech}
                            </Badge>
                            {s.level_code && <Badge tone="indigo">{s.level_code}</Badge>}
                            {s.topic_code && <Badge tone="neutral">{s.topic_code}</Badge>}
                            <Badge tone="neutral">{s.register}</Badge>
                          </div>
                          <p className="font-semibold text-slate-900">{s.gloss_vi}</p>
                          <p className="text-sm text-slate-700">{s.definition_en}</p>
                          {s.usage_note && (
                            <p className="text-xs text-amber-900 bg-amber-50 border border-amber-200 p-2 rounded">
                              Usage note: {s.usage_note}
                            </p>
                          )}
                          {s.examples.map((ex) => (
                            <div key={ex.id} className="text-xs border-l-2 border-teal-500 pl-2.5 flex items-start justify-between gap-2">
                              <div>
                                <p className="text-slate-900 font-medium">{ex.sentence}</p>
                                <p className="text-slate-500">{ex.translation_vi}</p>
                              </div>
                              <button
                                type="button"
                                aria-label="Listen to example"
                                onClick={() => speak(ex.sentence, "en-US")}
                                className="p-1 text-teal-700 hover:bg-teal-50 rounded cursor-pointer shrink-0"
                              >
                                <Volume2 className="h-3.5 w-3.5" />
                              </button>
                            </div>
                          ))}
                          {s.collocations.length > 0 && (
                            <div className="flex flex-wrap gap-1.5 pt-1">
                              {s.collocations.map((c) => (
                                <Badge key={c.id} tone="emerald">
                                  {c.phrase}
                                </Badge>
                              ))}
                            </div>
                          )}
                          {s.outgoing_relations.length > 0 && (
                            <div className="flex flex-wrap gap-1.5 pt-1">
                              {s.outgoing_relations.map((r) => (
                                <Badge key={r.id} tone={r.relation_type === "antonym" ? "rose" : "indigo"}>
                                  {r.relation_type}: {r.target_lemma} ({r.target_gloss_vi})
                                </Badge>
                              ))}
                            </div>
                          )}
                        </div>
                      ))}

                      {selected.word_family.length > 0 && (
                        <div>
                          <p className="text-xs font-semibold uppercase text-slate-500 mb-1">Word Family</p>
                          <div className="flex flex-wrap gap-2">
                            {selected.word_family.map((wf) => (
                              <Badge key={wf.id} tone="neutral">
                                {wf.lemma} ({wf.relation_type})
                              </Badge>
                            ))}
                          </div>
                        </div>
                      )}
                    </CardContent>
                  </Card>
                ) : (
                  <EmptyState title="Select a word" description="Click any entry on the left to inspect senses, US/UK IPA, collocations, relations, and examples." />
                )}
              </div>
            </div>
          )}
        </>
      ) : (
        <Card className="max-w-xl mx-auto">
          <CardHeader>
            <div className="flex flex-wrap items-center justify-between gap-2">
              <CardTitle>
                Flashcard Trainer {level ? `(${level})` : "(All Bands)"}
              </CardTitle>
              <Select
                aria-label="Flashcard mode"
                className="w-44"
                value={mode}
                onChange={(e) => setMode(e.target.value as typeof mode)}
              >
                <option value="recall">Active Recall</option>
                <option value="recognition">Recognition</option>
                <option value="spelling">Spelling</option>
                <option value="cloze">Cloze / Context</option>
                <option value="collocation">Collocation</option>
              </Select>
            </div>
            <CardDescription>
              Card {Math.min(cardIndex + 1, Math.max(1, cards.length))} of {cards.length} queued
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            {!currentCard ? (
              <EmptyState
                title="Session complete"
                description="All queued flashcards for this filter have been reviewed."
                action={
                  <Button onClick={() => void loadData(1)}>
                    Load Next Batch
                  </Button>
                }
              />
            ) : (
              <>
                <div className="rounded-xl border border-slate-200 bg-slate-50 p-6 text-center space-y-2">
                  <div className="flex justify-center gap-2">
                    <Badge tone="teal">{currentCard.part_of_speech}</Badge>
                    {currentCard.level && <Badge tone="indigo">{currentCard.level}</Badge>}
                  </div>
                  <p className="text-2xl font-bold text-slate-900">
                    {mode === "recall" || mode === "spelling" ? currentCard.gloss_vi : currentCard.lemma}
                  </p>
                  {mode !== "spelling" && currentCard.ipa && (
                    <p className="text-xs font-mono text-slate-500">{currentCard.ipa}</p>
                  )}
                  {mode !== "recall" && mode !== "spelling" && (
                    <Button size="sm" variant="ghost" onClick={() => speak(currentCard.lemma, "en-US")}>
                      <Volume2 className="h-4 w-4" /> Listen
                    </Button>
                  )}
                  {mode === "spelling" && !revealed && (
                    <Input
                      aria-label="Type English spelling"
                      placeholder="Type the English lemma..."
                      value={spellingInput}
                      onChange={(e) => setSpellingInput(e.target.value)}
                      className="max-w-xs mx-auto mt-3"
                    />
                  )}
                </div>

                {!revealed ? (
                  <Button className="w-full" onClick={() => setRevealed(true)}>
                    Show Answer & Context
                  </Button>
                ) : (
                  <div className="space-y-4">
                    <div className="rounded-lg border border-teal-200 bg-teal-50/50 p-4 space-y-1.5 text-sm">
                      <div className="flex items-center justify-between">
                        <p className="font-bold text-base text-slate-900">
                          {currentCard.lemma} <span className="font-mono text-xs text-slate-600">{currentCard.ipa}</span>
                        </p>
                        <Button size="sm" variant="outline" onClick={() => speak(currentCard.lemma, "en-US")}>
                          <Volume2 className="h-3.5 w-3.5" /> Listen
                        </Button>
                      </div>
                      <p className="text-slate-800">{currentCard.gloss_vi}</p>
                      <p className="text-slate-600">{currentCard.definition_en}</p>
                      {currentCard.example && <p className="italic text-slate-700 pt-1">“{currentCard.example}”</p>}
                      {currentCard.example_vi && <p className="text-xs text-slate-500">{currentCard.example_vi}</p>}
                      {currentCard.collocation && (
                        <p className="text-xs text-teal-800">Collocation: {currentCard.collocation}</p>
                      )}
                    </div>
                    <div className="grid grid-cols-4 gap-2">
                      <Button variant="danger" size="sm" onClick={() => void answerCard("again")}>
                        Again
                      </Button>
                      <Button variant="outline" size="sm" onClick={() => void answerCard("hard")}>
                        Hard
                      </Button>
                      <Button variant="secondary" size="sm" onClick={() => void answerCard("good")}>
                        Good
                      </Button>
                      <Button variant="primary" size="sm" onClick={() => void answerCard("easy")}>
                        Easy
                      </Button>
                    </div>
                  </div>
                )}
              </>
            )}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
