import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import fs from "node:fs";

type Matrix = {
  standards: Record<string, {
    purpose: string;
    required_controls: string[];
    evidence: string[];
  }>
};

function loadMatrix(): Matrix {
  const file = process.env.ENTERPRISE_STANDARDS_FILE || "data/control-matrix.json";
  const raw = fs.readFileSync(file, "utf-8");
  return JSON.parse(raw) as Matrix;
}

const server = new McpServer({
  name: "enterprise-standards",
  version: "0.1.0"
});

server.registerTool(
  "list_standards",
  {
    title: "List enterprise standards",
    description: "List available enterprise architecture standards in the local control matrix.",
    inputSchema: {}
  },
  async () => {
    const matrix = loadMatrix();
    return {
      content: [
        {
          type: "text",
          text: JSON.stringify(Object.keys(matrix.standards), null, 2)
        }
      ]
    };
  }
);

server.registerTool(
  "get_standard",
  {
    title: "Get enterprise standard",
    description: "Fetch one enterprise standard by key, such as private-endpoint, azure-ai-search, apim, or terraform.",
    inputSchema: {
      key: z.string().describe("The standard key to retrieve.")
    }
  },
  async ({ key }) => {
    const matrix = loadMatrix();
    const standard = matrix.standards[key];
    if (!standard) {
      return {
        content: [
          {
            type: "text",
            text: `No standard found for key '${key}'. Available keys: ${Object.keys(matrix.standards).join(", ")}`
          }
        ],
        isError: true
      };
    }
    return {
      content: [
        {
          type: "text",
          text: JSON.stringify({ key, ...standard }, null, 2)
        }
      ]
    };
  }
);

server.registerTool(
  "evaluate_controls",
  {
    title: "Evaluate controls",
    description: "Compare a proposed architecture text against the required controls for a standard.",
    inputSchema: {
      key: z.string().describe("The standard key to evaluate against."),
      architectureText: z.string().describe("The architecture/design text to evaluate.")
    }
  },
  async ({ key, architectureText }) => {
    const matrix = loadMatrix();
    const standard = matrix.standards[key];
    if (!standard) {
      return {
        content: [{ type: "text", text: `Unknown standard: ${key}` }],
        isError: true
      };
    }

    const lower = architectureText.toLowerCase();
    const results = standard.required_controls.map((control) => {
      const words = control.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
      const hits = words.filter((w) => lower.includes(w)).length;
      return {
        control,
        rough_match_score: Number((hits / Math.max(words.length, 1)).toFixed(2)),
        status: hits >= Math.ceil(words.length * 0.35) ? "possibly-addressed" : "missing-or-unclear"
      };
    });

    return {
      content: [
        {
          type: "text",
          text: JSON.stringify({ key, purpose: standard.purpose, results }, null, 2)
        }
      ]
    };
  }
);

const transport = new StdioServerTransport();
await server.connect(transport);
