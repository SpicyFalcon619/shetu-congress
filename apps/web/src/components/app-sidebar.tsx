"use client";

import { CalendarRange, ClipboardCheck, LayoutDashboard, ScrollText, ShieldCheck, Users } from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Suspense } from "react";

import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarRail,
} from "@/components/ui/sidebar";

import { usePersona } from "@/lib/persona";

import { AccountSwitcher } from "./account-switcher";
import { AppBadge } from "./arch-logo";

const NAV: { href: string; label: string; icon: typeof Users; roles?: string[] }[] = [
  { href: "/", label: "Overview", icon: LayoutDashboard },
  { href: "/leaves", label: "Leaves", icon: CalendarRange },
  { href: "/people", label: "People", icon: Users },
  { href: "/compliance", label: "Mandatory leave", icon: ClipboardCheck, roles: ["manager", "hr"] },
  { href: "/audit", label: "Audit log", icon: ScrollText },
];

function isActive(pathname: string | null, href: string) {
  if (pathname === null) return false;
  return href === "/" ? pathname === "/" : pathname.startsWith(href);
}

function Nav({ pathname }: { pathname: string | null }) {
  const { me } = usePersona();
  return (
    <SidebarMenu>
      {NAV.filter((n) => !n.roles || (me && n.roles.includes(me.role))).map(({ href, label, icon: Icon }) => (
        <SidebarMenuItem key={href}>
          <SidebarMenuButton
            asChild
            isActive={isActive(pathname, href)}
            tooltip={label}
            className="data-[active=true]:bg-sidebar-accent data-[active=true]:font-semibold data-[active=true]:text-foreground [&[data-active=true]>svg]:text-crimson"
          >
            <Link href={href}>
              <Icon />
              <span>{label}</span>
            </Link>
          </SidebarMenuButton>
        </SidebarMenuItem>
      ))}
    </SidebarMenu>
  );
}

function CurrentNav() {
  return <Nav pathname={usePathname()} />;
}

export function AppSidebar() {
  const { me } = usePersona();
  const org = me?.organization.replace(" (synthetic)", "") ?? "";
  return (
    <Sidebar collapsible="icon" role="complementary" aria-label="Shetu sidebar">
      <SidebarHeader>
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton size="lg" asChild>
              <Link href="/">
                {/* size-8! beats the menu button's rule that shrinks every icon to 16px. */}
                <AppBadge className="size-8!" />
                <span className="grid leading-tight">
                  <span className="text-[14px] font-semibold text-foreground">
                    Shetu <span className="font-bangla font-semibold text-crimson">সেতু</span>
                  </span>
                  <span className="truncate text-2xs text-muted-foreground">{org}</span>
                </span>
              </Link>
            </SidebarMenuButton>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <SidebarGroup>
          <SidebarGroupLabel className="text-sidebar-foreground">Workspace</SidebarGroupLabel>
          <SidebarGroupContent role="navigation" aria-label="Workspace">
            <Suspense fallback={<Nav pathname={null} />}>
              <CurrentNav />
            </Suspense>
          </SidebarGroupContent>
        </SidebarGroup>
        <SidebarGroup className="mt-auto group-data-[collapsible=icon]:hidden">
          <div className="rounded-lg border bg-card p-3 text-xs leading-relaxed text-muted-foreground">
            <p className="mb-1 flex items-center gap-1.5 font-semibold text-foreground">
              <ShieldCheck className="size-3.5 text-leaf" />
              How Shetu decides
            </p>
            AI proposes, rules check, people decide. Shetu never asks why someone is away and never ranks
            people.
          </div>
        </SidebarGroup>
      </SidebarContent>
      <SidebarFooter>
        <SidebarMenu>
          <SidebarMenuItem>
            <AccountSwitcher />
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarFooter>
      <SidebarRail />
    </Sidebar>
  );
}
