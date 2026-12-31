import * as React from "react";
import { cn } from "@/shared/lib/utils";

type Tone = "neutral" | "teal" | "amber" | "rose" | "emerald" | "indigo";

const toneClasses: Record<Tone, string> = {
  neutral: "bg-slate-100 text-slate-700 border-slate-200",
  teal: "bg-teal-50 text-teal-800 border-teal-200",
  amber: "bg-amber-50 text-amber-800 border-amber-200",
  rose: "bg-rose-50 text-rose-800 border-rose-200",
  emerald: "bg-emerald-50 text-emerald-800 border-emerald-200",
  indigo: "bg-indigo-50 text-indigo-800 border-indigo-200",
};

export function Badge({
  tone = "neutral",
  className,
  ...props
}: React.HTMLAttributes<HTMLSpanElement> & { tone?: Tone }) {
  return (
    <span
      className={cn(
        "inline-flex items-center rounded-md border px-2 py-0.5 text-xs font-medium",
        toneClasses[tone],
        className
      )}
      {...props}
    />
  );
}
