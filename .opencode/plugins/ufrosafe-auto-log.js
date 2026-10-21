/**
 * UFROSafe project-local prompt logging for OpenCode.
 * The chat.message hook runs before the agent processes a user-submitted turn.
 * It passes raw TEXT parts to the shared Python log script, which is responsible
 * for redaction checks, milestone gates, isolated Git commit and optional push.
 * No attachment bytes are saved. A failed log/commit blocks this message.
 *
 * This plugin must be inspected and trusted by each collaborator: it executes
 * Python and may create Git commits/pushes on the collaborator's branch.
 */
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const script = resolve(root, "tools/prompt_hook.py");

export const UFROSafePromptLog = async () => ({
  "chat.message": async (input, output) => {
    // Preserve the original human-visible TEXT parts: do not log injected context.
    const prompt = output.parts
      .filter((part) => part?.type === "text" && typeof part.text === "string")
      .map((part) => part.text)
      .join("\n");
    if (!prompt.trim()) {
      throw new Error("UFROSafe: no textual prompt was captured. No AI Usage Log entry was committed.");
    }

    const payload = {
      hook_event_name: "UserPromptSubmit",  // normalize to shared Python input
      prompt,
      session_id: input.sessionID ?? "not-provided",
      turn_id: input.messageID ?? output.message?.id ?? "",
    };
    // Respect an explicit Python override for installations with a custom path.
    const configured = process.env.UX_HARNESS_PYTHON;
    const isWindows = process.platform === "win32";
    const python = configured || (isWindows ? "py" : "python3");
    const args = [
      ...(isWindows && !configured ? ["-3"] : []),
      script,
      "--client", "opencode",
    ];
    const child = spawnSync(python, args, {
      cwd: root,
      input: JSON.stringify(payload),
      encoding: "utf8",
      timeout: 30000,
      maxBuffer: 4 * 1024 * 1024,
      windowsHide: true,
    });

    if (child.error || child.status !== 0) {
      throw new Error("UFROSafe: cannot run the logging script. " +
        (child.error?.message || child.stderr?.trim() || `exit ${child.status}`));
    }
    let result;
    try {
      result = JSON.parse(child.stdout.trim());
    } catch {
      throw new Error("UFROSafe: invalid response from the Python prompt logger. Prompt blocked.");
    }
    if (result?.decision === "block") {
      throw new Error("UFROSafe: " + (result.reason || "Prompt could not be logged."));
    }
    const context = result?.hookSpecificOutput?.additionalContext;
    if (typeof context !== "string" || !(/Saved AI-|Already recorded: AI-/.test(context))) {
      throw new Error("UFROSafe: logger did not confirm a Git commit. Prompt blocked.");
    }

    // Add the up-to-date learning/design context AFTER the original prompt
    // has been recorded. Original prompt text is unchanged in ai_log/entries/.
    output.parts.push({
      type: "text",
      text: "\n[UFROSAFE HARNESS: AUTOMATIC CONTEXT — NOT PART OF ORIGINAL USER PROMPT]\n" +
        context + "\n[/UFROSAFE HARNESS]",
    });
  },
});
