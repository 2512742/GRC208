/**
 * View files inside the app: evidence (fetched from the API) and files chosen for upload.
 *
 * Security: the server still sends evidence as an attachment with a sandbox policy; it is never
 * rendered by the browser as a page. Here the bytes are fetched and drawn by the app itself:
 * images as <img> (blob URL), PDFs as canvases through PDF.js (no scripts from the file run),
 * CSV and text as escaped text. Word and Excel files are not previewed; they can be downloaded.
 */
import { ArrowDownTrayIcon, DocumentIcon } from "@heroicons/react/24/outline";
import { lazy, Suspense, useEffect, useMemo, useState } from "react";

import { download } from "../api/client";
import type { EvidenceOut } from "../api/types";
import { formatBytes } from "../lib/format";
import { Modal } from "./Modal";
import { useToast } from "./Toast";
import { DateTime, Loading, Notice } from "./ui";

const PdfPages = lazy(() => import("./PdfPages"));

export type PreviewKind = "pdf" | "image" | "csv" | "text" | "none";

export function previewKind(name: string, mime?: string): PreviewKind {
  const ext = name.toLowerCase().split(".").pop() ?? "";
  if (mime === "application/pdf" || ext === "pdf") return "pdf";
  if (mime?.startsWith("image/") || ["png", "jpg", "jpeg"].includes(ext)) return "image";
  if (mime === "text/csv" || ext === "csv") return "csv";
  if (mime === "text/plain" || ext === "txt") return "text";
  return "none";
}

/** Minimal CSV reader (quotes, escaped quotes, commas and newlines inside quotes). */
export function parseCsv(text: string, maxRows = 200): string[][] {
  const rows: string[][] = [];
  let row: string[] = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') {
        cell += '"';
        i++;
      } else if (c === '"') quoted = false;
      else cell += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") {
      row.push(cell);
      cell = "";
    } else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(cell);
      rows.push(row);
      row = [];
      cell = "";
      if (rows.length >= maxRows) return rows;
    } else cell += c;
  }
  if (cell !== "" || row.length) {
    row.push(cell);
    rows.push(row);
  }
  return rows;
}

function useObjectUrl(blob: Blob | null): string | null {
  const url = useMemo(() => (blob ? URL.createObjectURL(blob) : null), [blob]);
  useEffect(() => () => {
    if (url) URL.revokeObjectURL(url);
  }, [url]);
  return url;
}

function useText(blob: Blob | null, enabled: boolean): string | null {
  const [text, setText] = useState<string | null>(null);
  useEffect(() => {
    let live = true;
    setText(null);
    if (blob && enabled) blob.text().then((t) => live && setText(t.replace(/^\uFEFF/, "")));
    return () => {
      live = false;
    };
  }, [blob, enabled]);
  return text;
}

/** Renders a file's content; `compact` is the small preview shown before uploading. */
export function FilePreview({ blob, name, compact }: { blob: Blob | null; name: string; compact?: boolean }) {
  const kind = previewKind(name, blob?.type);
  const url = useObjectUrl(kind === "image" ? blob : null);
  const text = useText(blob, kind === "csv" || kind === "text");
  if (!blob) return <Loading label="Opening the file…" />;
  if (kind === "image" && url)
    return (
      <img
        src={url}
        alt={`Preview of ${name}`}
        className={compact ? "max-h-48 w-auto border border-line" : "mx-auto max-w-full border border-line"}
      />
    );
  if (kind === "pdf")
    return (
      <Suspense fallback={<Loading label="Opening the PDF…" />}>
        <PdfPages blob={blob} maxPages={compact ? 1 : undefined} compact={compact} />
      </Suspense>
    );
  if (kind === "csv") {
    if (text === null) return <Loading />;
    const rows = parseCsv(text, compact ? 6 : 500);
    const [head, ...body] = rows;
    return (
      <div className={`overflow-auto border border-line ${compact ? "max-h-48" : "max-h-[70dvh]"}`} data-allow-overflow>
        <table className="min-w-full text-left text-xs">
          <thead className="sticky top-0 bg-container">
            <tr>{head?.map((h, i) => <th key={i} className="whitespace-nowrap border-b border-line px-2 py-1 font-semibold">{h}</th>)}</tr>
          </thead>
          <tbody>
            {body.map((r, i) => (
              <tr key={i} className="border-b border-line last:border-0">
                {r.map((c, j) => <td key={j} className="whitespace-nowrap px-2 py-1">{c}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    );
  }
  if (kind === "text") {
    if (text === null) return <Loading />;
    return (
      <pre className={`overflow-auto whitespace-pre-wrap break-words border border-line p-3 text-xs ${compact ? "max-h-48" : "max-h-[70dvh]"}`}>
        {compact ? text.slice(0, 1500) : text}
      </pre>
    );
  }
  return (
    <div className="flex items-center gap-3 border border-line p-3 text-sm text-muted">
      <DocumentIcon className="h-8 w-8 shrink-0" aria-hidden />
      <span>No preview for this type of file (Word and Excel files open in their own apps). Download it to open it.</span>
    </div>
  );
}

/** Opens an evidence file in the app. */
export function EvidenceViewer({ evidence, onClose }: { evidence: EvidenceOut; onClose: () => void }) {
  const toast = useToast();
  const [blob, setBlob] = useState<Blob | null>(null);
  const [error, setError] = useState<string | null>(null);
  const path = evidence.download_url.replace(/^\/api/, "");
  useEffect(() => {
    let live = true;
    fetch(`/api${path}`, { credentials: "same-origin" })
      .then(async (r) => {
        if (!r.ok) throw new Error(r.status === 401 ? "Your session has ended. Sign in again." : "The file could not be opened.");
        const data = await r.arrayBuffer();
        if (live) setBlob(new Blob([data], { type: evidence.mime_type }));
      })
      .catch((e: Error) => live && setError(e.message));
    return () => {
      live = false;
    };
  }, [path, evidence.mime_type]);
  return (
    <Modal
      open
      full
      onClose={onClose}
      title={<span className="break-all">{evidence.original_name}</span>}
      footer={
        <>
          <button type="button" className="btn-secondary" onClick={onClose}>
            Close
          </button>
          <button type="button" className="btn-primary" onClick={() => download(path).catch(toast.error)}>
            <ArrowDownTrayIcon className="h-4 w-4" aria-hidden /> Download
          </button>
        </>
      }
    >
      <div className="flex flex-col gap-3">
        <div className="text-xs text-muted">
          {formatBytes(evidence.size_bytes)} · {evidence.uploaded_by.full_name} · <DateTime iso={evidence.uploaded_at} />
          {evidence.description ? ` · ${evidence.description}` : ""}
          {evidence.superseded_by_id ? " · Superseded by a later file" : ""}
          <div className="mono-data break-all" title="SHA-256 fingerprint">SHA-256 {evidence.sha256}</div>
        </div>
        {error ? <Notice tone="danger">{error}</Notice> : <FilePreview blob={blob} name={evidence.original_name} />}
      </div>
    </Modal>
  );
}
