import { describe, expect, it, vi } from "vitest";

vi.mock("@/stores/canvasStore", () => ({ default: () => ({ activeCanvas: null, selectBlock: vi.fn() }) }));
vi.mock("@/stores/componentStore", () => ({ default: () => ({}) }));
vi.mock("@/translation", () => ({ __: (text: string) => text }));
vi.mock("frappe-ui", () => ({ toast: {}, dialog: vi.fn(), FileUploadHandler: class {} }));
vi.mock("@/utils/editorDemo", () => ({ editorDemo: {} }));

import Block from "@/block";

describe("Block.duplicateBlock", () => {
	it("shifts a copy placed in % by a % and one placed in px by px", () => {
		const pin = (blockId: string, left: string, top: string) => ({
			blockId,
			baseStyles: { position: "absolute", left, top },
		});
		const map = new Block({
			blockId: "map",
			baseStyles: { position: "relative" },
			children: [pin("percent", "38.4%", "30%"), pin("pixels", "120px", "40px")],
		} as unknown as BlockOptions);
		const [percent, pixels] = map.children;

		percent.duplicateBlock();
		pixels.duplicateBlock();

		const positions = map.children.map((block) => [block.getStyle("left"), block.getStyle("top")]);
		expect(positions).toEqual([
			["38.4%", "30%"],
			["40.4%", "32%"],
			["120px", "40px"],
			["140px", "60px"],
		]);
	});
});
