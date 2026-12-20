import { error } from "@sveltejs/kit";
import type { PageLoad } from "./$types";

import { buildPresetPayload, getScriptPreset } from "$lib/scripts/presets";

export const load: PageLoad = async ({ params, fetch }) => {
  const preset = getScriptPreset(params.script);

  if (!preset) {
    throw error(404, `Unknown script preset: ${params.script}`);
  }

  const resp = await fetch("/api/translate", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(buildPresetPayload(preset)),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => "");
    return {
      translated: null,
      error: `Ошибка перевода: ${resp.status} ${text}`,
      pending: false,
      metaName: preset.name,
      preset,
    };
  }

  return {
    translated: await resp.json(),
    error: null,
    pending: false,
    metaName: preset.name,
    preset,
  };
};
