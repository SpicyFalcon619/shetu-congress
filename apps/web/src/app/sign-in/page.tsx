"use client";

import { ArrowRight } from "lucide-react";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useState } from "react";

import { orgsOf, sortPeople } from "@/components/account-switcher";
import { ArchLogo } from "@/components/arch-logo";
import { Avatar, Button, ErrorNote } from "@/components/shared";
import {
  Command,
  CommandEmpty,
  CommandGroup,
  CommandInput,
  CommandItem,
  CommandList,
} from "@/components/ui/command";
import { ROLE_LABEL } from "@/lib/labels";
import { usePersona } from "@/lib/persona";

const SUGGESTED = ["rafiq", "nusrat", "farzana"];
const DEMO_PASSWORD = "shetu-demo-2026";

export default function SignInPage() {
  return (
    <Suspense>
      <SignIn />
    </Suspense>
  );
}

function SignIn() {
  const { people, choose } = usePersona();
  const router = useRouter();
  const params = useSearchParams();
  const [username, setUsername] = useState(params.get("user") ?? "");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const signIn = (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    choose(username.trim(), password)
      .then(() => router.push("/"))
      .catch((err: unknown) => {
        setError(err instanceof Error ? err.message : "Wrong username or password.");
        setBusy(false);
      });
  };
  const fill = (id: string) => {
    setUsername(id);
    setPassword(DEMO_PASSWORD);
    setError(null);
  };
  const suggested = SUGGESTED.map((id) => people.find((p) => p.id === id)).filter(
    (p): p is NonNullable<typeof p> => Boolean(p),
  );

  return (
    <div className="grid min-h-dvh lg:h-dvh lg:grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)] lg:overflow-hidden">
      <aside className="relative hidden flex-col justify-between overflow-hidden bg-crimson-deep p-10 text-white lg:flex lg:h-dvh">
        <div className="flex items-center gap-3">
          <ArchLogo onDark className="h-7 w-auto" />
          <span className="text-lg font-semibold">
            Shetu <span className="font-bangla text-rose">সেতু</span>
          </span>
        </div>
        <div className="max-w-md">
          <p className="text-[40px] leading-[1.08] font-semibold tracking-[-0.03em] text-balance">
            Map the job. Hold the role. <span className="text-rose">Guard the return.</span>
          </p>
          <p className="mt-5 text-[15px] leading-relaxed text-white/75">
            Shetu keeps a job safe while its owner is on leave. It finds the work nobody wrote down, checks
            every cover plan against clear rules, and makes sure nothing moves for good without the
            employee&rsquo;s agreement.
          </p>
        </div>
        <ArchLogo
          onDark
          className="pointer-events-none absolute -right-24 -bottom-10 h-auto w-[34rem] opacity-[0.07]"
        />
        <p className="text-xs text-white/60">
          Built for maternity leave. Works for any planned leave, and never asks why.
        </p>
      </aside>

      <main className="flex items-center justify-center bg-background px-4 py-8 sm:px-8 lg:h-dvh lg:overflow-y-auto">
        <div className="w-full max-w-md">
          <div className="mb-8 flex items-center gap-2.5 lg:hidden">
            <ArchLogo className="h-6 w-auto" />
            <span className="text-lg font-semibold">Shetu</span>
          </div>
          <h1 className="text-2xl font-semibold tracking-[-0.02em]">Sign in to Shetu</h1>
          <p className="mt-1.5 text-[13px] text-muted-foreground">
            Each account sees only what its role allows, and every permission is checked on the server.
          </p>

          <form className="mt-5 grid gap-3" onSubmit={signIn}>
            <label className="grid gap-1.5 text-xs font-semibold text-ink-2">
              Username
              <input
                name="username"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                className="h-10 rounded-lg border border-line-strong bg-panel px-3 text-[14px] font-normal text-foreground outline-none focus:border-crimson"
              />
            </label>
            <label className="grid gap-1.5 text-xs font-semibold text-ink-2">
              Password
              <input
                name="password"
                type="password"
                autoComplete="current-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="h-10 rounded-lg border border-line-strong bg-panel px-3 text-[14px] font-normal text-foreground outline-none focus:border-crimson"
              />
            </label>
            <Button type="submit" busy={busy} disabled={!username.trim() || !password}>
              Sign in
            </Button>
            <ErrorNote message={error ?? undefined} />
          </form>

          <div className="mt-6 rounded-xl border bg-card px-4 py-3">
            <p className="text-[13px] font-semibold">Demo accounts for judges</p>
            <p className="mt-0.5 text-xs text-muted-foreground">
              Pick one to fill the form. Every demo account uses the password{" "}
              <span className="font-semibold whitespace-nowrap text-foreground">{DEMO_PASSWORD}</span>.
            </p>
          </div>

          {suggested.length > 0 && (
            <div className="mt-5 grid gap-2">
              {suggested.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => fill(p.id)}
                  className="group flex items-center gap-3 rounded-xl border bg-card px-4 py-3 text-left shadow-[0_1px_2px_rgba(34,32,35,0.04)] transition-colors hover:border-crimson/40 hover:bg-blush/30"
                >
                  <Avatar name={p.name} />
                  <span className="grid min-w-0 flex-1 leading-tight">
                    <span className="text-[14px] font-semibold">{p.name}</span>
                    <span className="truncate text-xs text-muted-foreground">
                      {ROLE_LABEL[p.role]} · {p.job_title}
                    </span>
                  </span>
                  <ArrowRight className="size-4 text-muted-foreground transition-transform group-hover:translate-x-0.5 group-hover:text-crimson" />
                </button>
              ))}
            </div>
          )}

          <div className="mt-4 flex items-center gap-3 text-2xs font-medium text-muted-foreground">
            <span className="h-px flex-1 bg-border" />
            or find another account
            <span className="h-px flex-1 bg-border" />
          </div>

          <Command className="mt-3 rounded-xl border bg-card shadow-[0_1px_2px_rgba(34,32,35,0.04)]">
            <CommandInput placeholder="Search people" />
            <CommandList className="max-h-[max(8.5rem,calc(100dvh-29rem))]">
              <CommandEmpty>No one by that name.</CommandEmpty>
              {orgsOf(people).map((org) => (
                <CommandGroup key={org} heading={org}>
                  {sortPeople(people.filter((p) => p.organization === org)).map((p) => (
                    <CommandItem
                      key={p.id}
                      value={`${p.name} ${ROLE_LABEL[p.role]} ${p.job_title} ${org}`}
                      onSelect={() => fill(p.id)}
                      className="gap-2.5"
                    >
                      <Avatar name={p.name} size="sm" />
                      <span className="flex-1 truncate text-[13px] font-medium">{p.name}</span>
                      <span className="text-2xs text-muted-foreground">{ROLE_LABEL[p.role]}</span>
                    </CommandItem>
                  ))}
                </CommandGroup>
              ))}
            </CommandList>
          </Command>
          <p className="mt-4 text-center text-2xs text-muted-foreground">
            Synthetic demo data. Every person and organization here is invented.
          </p>
        </div>
      </main>
    </div>
  );
}
