"use client";

import { useQuery } from "@tanstack/react-query";
import { ExternalLink } from "lucide-react";
import { useState } from "react";

import { Avatar, Panel, PanelHeader } from "@/components/shared";
import { api, type LeaveDetail, unwrap } from "@/lib/api/client";

/** The messages Shetu sends cover colleagues once a plan is approved. The demo shows, never sends. */
export function Outbox({ leave, personaId }: { leave: LeaveDetail; personaId: string }) {
  const approved = leave.assignments.some((a) => a.status === "approved" && a.cover_person_id);
  const box = useQuery({
    queryKey: ["outbox", leave.id, personaId, leave.assignments.map((a) => a.cover_person_id).join()],
    queryFn: () =>
      unwrap(api.GET("/api/v1/leaves/{leave_id}/outbox", { params: { path: { leave_id: leave.id } } })),
    enabled: approved,
  });
  const [open, setOpen] = useState<string | null>(null);
  const first = leave.employee.name.split(" ")[0];
  if (!approved || !box.data?.length) return null;

  return (
    <Panel>
      <PanelHeader
        title="Messages to cover colleagues"
        description={`Each colleague gets a private link to their own duties; no account needed. Nothing is sent to ${first}. In this demo the messages are shown here, not emailed.`}
      />
      <ul className="divide-y divide-line">
        {box.data.map((m) => (
          <li key={m.person_id}>
            <button
              type="button"
              aria-expanded={open === m.person_id}
              onClick={() => setOpen(open === m.person_id ? null : m.person_id)}
              className="flex w-full items-center gap-3 px-5 py-3 text-left hover:bg-accent"
            >
              <Avatar name={m.to_name} size="sm" />
              <span className="min-w-0 flex-1">
                <span className="block text-[13px] font-semibold">{m.to_name}</span>
                <span className="block truncate text-xs text-muted-foreground">{m.subject}</span>
              </span>
              <span className="text-xs font-medium text-crimson">
                {open === m.person_id ? "Hide" : "Preview"}
              </span>
            </button>
            {open === m.person_id && (
              <div className="grid gap-3 px-5 pb-4">
                <pre className="rounded-lg border border-line bg-panel p-4 font-sans text-[13px] leading-relaxed whitespace-pre-wrap">
                  {m.body}
                </pre>
                <a
                  href={m.link}
                  target="_blank"
                  rel="noreferrer"
                  className="flex items-center gap-1.5 text-[13px] font-semibold text-crimson hover:underline"
                >
                  Open {m.to_name.split(" ")[0]}&rsquo;s link
                  <ExternalLink className="size-3.5" aria-hidden />
                </a>
              </div>
            )}
          </li>
        ))}
      </ul>
    </Panel>
  );
}
