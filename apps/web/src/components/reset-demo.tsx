"use client";

import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useState } from "react";

import { Button, ErrorNote } from "@/components/shared";
import { api, unwrap } from "@/lib/api/client";

/** HR only: put the synthetic demo back to its starting state. Asks once before it acts. */
export function ResetDemo() {
  const qc = useQueryClient();
  const [asking, setAsking] = useState(false);
  const reset = useMutation({
    mutationFn: () => unwrap(api.POST("/api/v1/demo/reset")),
    onSuccess: () => {
      setAsking(false);
      void qc.invalidateQueries({ predicate: (q) => q.queryKey[0] !== "personas" });
    },
  });

  if (!asking) {
    return (
      <Button variant="secondary" size="sm" onClick={() => setAsking(true)}>
        Reset demo data
      </Button>
    );
  }
  return (
    <div className="flex flex-wrap items-center gap-2">
      <span className="text-xs text-muted-foreground">Every leave goes back to the start. Continue?</span>
      <Button size="sm" busy={reset.isPending} onClick={() => reset.mutate()}>
        Reset
      </Button>
      <Button variant="ghost" size="sm" onClick={() => setAsking(false)}>
        Cancel
      </Button>
      <ErrorNote message={reset.error?.message} />
    </div>
  );
}
