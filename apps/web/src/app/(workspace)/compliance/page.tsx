"use client";

import { useQuery } from "@tanstack/react-query";
import Link from "next/link";

import { Avatar, Badge, Empty, ErrorNote, PageHeader, Panel, type Tone } from "@/components/shared";
import { buttonVariants } from "@/components/ui/button";
import { api, unwrap } from "@/lib/api/client";
import { formatDate } from "@/lib/format";
import { usePersona } from "@/lib/persona";

const STATUS: Record<"scheduled" | "short" | "missing", { label: string; tone: Tone }> = {
  scheduled: { label: "Scheduled", tone: "leaf" },
  short: { label: "Too short", tone: "gold" },
  missing: { label: "Not scheduled", tone: "crimson" },
};
const PLAN = { none: "No cover plan", proposed: "Plan proposed", approved: "Plan approved" } as const;

/**
 * Mandatory annual leave. One unbroken block a year; the number of days is a setting of the
 * organization. It counts days and never knows or asks why anyone is away.
 * AI NOTE: this page is deliberately plain. The front-end redesign is tracked in
 * docs/FRONTEND-BRIEF.md; keep the data and the wording, restyle freely.
 */
export default function CompliancePage() {
  const { me, ready } = usePersona();
  const allowed = me?.role === "manager" || me?.role === "hr";
  const report = useQuery({
    queryKey: ["mandatory-leave", me?.id],
    enabled: allowed,
    queryFn: () => unwrap(api.GET("/api/v1/compliance/mandatory-leave")),
  });

  if (!ready || !me) return null;
  if (!allowed) {
    return (
      <Panel>
        <Empty title="Managers and HR only">This view is for the manager or HR of the organization.</Empty>
      </Panel>
    );
  }
  const data = report.data;

  return (
    <div className="grid gap-5 [&>*]:min-w-0">
      <PageHeader
        title="Mandatory leave"
        description={
          data
            ? `${data.year}: one unbroken block of ${data.required_days} days. The number of days is this organization's setting. Shetu counts days and never asks why anyone is away.`
            : "One unbroken block of leave a year."
        }
      />
      <ErrorNote message={report.error?.message} />
      {data && (
        <>
          <dl className="grid grid-cols-3 rounded-xl border bg-card text-center">
            {[
              ["Scheduled", data.scheduled],
              ["Too short", data.short],
              ["Not scheduled", data.missing],
            ].map(([k, v]) => (
              <div key={k} className="border-r px-3 py-3 last:border-r-0">
                <dd className="text-lg font-extrabold">{v}</dd>
                <dt className="text-2xs font-semibold text-muted-foreground">{k}</dt>
              </div>
            ))}
          </dl>
          <Panel>
            <div className="overflow-x-auto">
              <table className="w-full min-w-[44rem] text-[13px]">
                <thead>
                  <tr className="border-b border-line text-left text-2xs font-semibold text-muted-foreground">
                    <th className="px-5 py-2.5 font-semibold">Person</th>
                    <th className="px-3 py-2.5 font-semibold">This year</th>
                    <th className="px-3 py-2.5 font-semibold">Leave</th>
                    <th className="px-3 py-2.5 font-semibold">Cover</th>
                    {me.role === "manager" && (
                      <th scope="col" className="px-5 py-2.5 text-right font-semibold">
                        <span className="sr-only">Action</span>
                      </th>
                    )}
                  </tr>
                </thead>
                <tbody className="divide-y divide-line">
                  {data.rows.map((r) => (
                    <tr key={r.person.id}>
                      <td className="px-5 py-3">
                        <span className="flex items-center gap-3">
                          <Avatar name={r.person.name} />
                          <span>
                            <span className="block font-bold">{r.person.name}</span>
                            <span className="block text-xs text-muted-foreground">{r.person.job_title}</span>
                          </span>
                        </span>
                      </td>
                      <td className="px-3 py-3">
                        <Badge tone={STATUS[r.status].tone}>{STATUS[r.status].label}</Badge>
                      </td>
                      <td className="px-3 py-3 text-ink-2">
                        {r.leave_id && r.starts_on && r.ends_on ? (
                          <Link href={`/leaves/${r.leave_id}`} className="underline-offset-2 hover:underline">
                            {formatDate(r.starts_on)} to {formatDate(r.ends_on)}
                            <span className="text-muted-foreground">
                              {" "}
                              · {r.days} days in {data.year}
                            </span>
                          </Link>
                        ) : (
                          <span className="text-muted-foreground">None this year</span>
                        )}
                      </td>
                      <td className="px-3 py-3 text-ink-2">{r.leave_id ? PLAN[r.plan] : "-"}</td>
                      {me.role === "manager" && (
                        <td className="px-5 py-3 text-right">
                          {r.status !== "scheduled" && (
                            <Link
                              href={`/leaves/new?employee=${r.person.id}&days=${data.required_days}`}
                              className={buttonVariants({ size: "sm", variant: "outline" })}
                            >
                              Start leave
                            </Link>
                          )}
                        </td>
                      )}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Panel>
        </>
      )}
    </div>
  );
}
