"use client";

import { createContext, useContext, type ReactNode } from "react";
import { useDeckNavigation } from "@/lib/useDeckNavigation";

type DeckNav = ReturnType<typeof useDeckNavigation>;

const DeckNavContext = createContext<DeckNav | null>(null);

export function DeckNavProvider({ children }: { children: ReactNode }) {
  const deckNav = useDeckNavigation();
  return <DeckNavContext.Provider value={deckNav}>{children}</DeckNavContext.Provider>;
}

export function useDeckNav() {
  const ctx = useContext(DeckNavContext);
  if (!ctx) {
    throw new Error("useDeckNav must be used within a DeckNavProvider");
  }
  return ctx;
}
