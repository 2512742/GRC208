/**
 * PDF pages drawn with PDF.js (legacy build, so older iPhones and Android browsers work too).
 * Loaded on demand: the library is only downloaded when someone opens a PDF.
 * No script inside a PDF runs: PDF.js draws the pages; eval is disabled.
 */
import { GlobalWorkerOptions, getDocument } from "pdfjs-dist/legacy/build/pdf.mjs";
import workerUrl from "pdfjs-dist/legacy/build/pdf.worker.min.mjs?url";
import { useEffect, useRef, useState } from "react";

import { Notice } from "./ui";

GlobalWorkerOptions.workerSrc = workerUrl;

export default function PdfPages({ blob, maxPages, compact }: { blob: Blob; maxPages?: number; compact?: boolean }) {
  const holder = useRef<HTMLDivElement>(null);
  const [pages, setPages] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    const node = holder.current;
    if (!node) return;
    node.replaceChildren();
    setError(null);
    (async () => {
      const data = new Uint8Array(await blob.arrayBuffer());
      const pdf = await getDocument({ data, isEvalSupported: false, useSystemFonts: true }).promise;
      if (cancelled) return;
      setPages(pdf.numPages);
      const count = Math.min(pdf.numPages, maxPages ?? pdf.numPages);
      const ratio = window.devicePixelRatio || 1;
      for (let n = 1; n <= count && !cancelled; n++) {
        const page = await pdf.getPage(n);
        const width = Math.min(node.clientWidth || 600, compact ? 260 : 1000);
        const base = page.getViewport({ scale: 1 });
        const viewport = page.getViewport({ scale: (width / base.width) * ratio });
        const canvas = document.createElement("canvas");
        canvas.width = Math.floor(viewport.width);
        canvas.height = Math.floor(viewport.height);
        canvas.style.width = `${Math.floor(viewport.width / ratio)}px`;
        canvas.className = "mx-auto mb-3 block max-w-full border border-line bg-white shadow-sm";
        canvas.setAttribute("aria-label", `Page ${n} of ${pdf.numPages}`);
        canvas.setAttribute("role", "img");
        node.appendChild(canvas);
        await page.render({ canvasContext: canvas.getContext("2d")!, viewport }).promise;
      }
    })().catch(() => !cancelled && setError("This PDF could not be displayed. Download it to open it."));
    return () => {
      cancelled = true;
    };
  }, [blob, maxPages, compact]);

  return (
    <div>
      {error && <Notice tone="danger">{error}</Notice>}
      <div ref={holder} />
      {compact && pages !== null && pages > 1 && <p className="text-xs text-muted">Page 1 of {pages}</p>}
    </div>
  );
}
