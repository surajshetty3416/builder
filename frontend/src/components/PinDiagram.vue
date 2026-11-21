<template>
	<div class="relative size-20 shrink-0 rounded-[10px] bg-surface-gray-2">
		<div
			class="absolute inset-6 rounded-[4px] border border-outline-gray-2 bg-surface-base"
			aria-hidden="true" />
		<Tooltip v-for="control in controls" :key="control.key" :text="control.tooltip" :hoverDelay="300">
			<button
				type="button"
				class="group absolute flex items-center justify-center rounded-[4px] outline-none focus-visible:ring-2 focus-visible:ring-outline-gray-3"
				:class="[control.area, { 'cursor-not-allowed': control.disabled }]"
				:aria-label="control.tooltip"
				:aria-pressed="control.pressed"
				:aria-disabled="control.disabled"
				@mouseenter="hovered = control.key"
				@mouseleave="hovered = null"
				@click="control.toggle">
				<span
					class="rounded-full transition-colors"
					:class="[
						control.line,
						control.pressed
							? 'bg-surface-gray-8'
							: control.disabled
								? 'bg-surface-gray-3'
								: control.previewed
									? 'bg-surface-gray-6'
									: 'bg-surface-gray-4 group-hover:bg-surface-gray-6',
					]" />
			</button>
		</Tooltip>
	</div>
</template>
<script setup lang="ts">
import { __ } from "@/translation";
import { axisOf, edgeOf, type Axis, type BlockPins } from "@/utils/positionPins";
import type { Side } from "@/utils/positionValues";
import { Tooltip } from "frappe-ui";
import { computed, ref } from "vue";

const props = defineProps<{
	pins: BlockPins;
}>();

const emit = defineEmits<{
	toggle: [side: Side];
	toggleCenter: [axes: Axis[]];
}>();

// the diagram is 80px with the block drawn as the 32px box in its middle
const EDGES = [
	{ side: "top", area: "left-[30px] top-0 h-6 w-5", line: "h-3.5 w-0.5" },
	{ side: "right", area: "right-0 top-[30px] h-5 w-6", line: "h-0.5 w-3.5" },
	{ side: "bottom", area: "bottom-0 left-[30px] h-6 w-5", line: "h-3.5 w-0.5" },
	{ side: "left", area: "left-0 top-[30px] h-5 w-6", line: "h-0.5 w-3.5" },
] as const;

// both centre lines cross the 32px box, so each takes the two triangles nearest to it;
// the dot where they cross centres both
const CENTERS: { axes: Axis[]; area: string; line: string }[] = [
	{
		axes: ["x"],
		area: "inset-6 [clip-path:polygon(0_0,100%_0,50%_50%,100%_100%,0_100%,50%_50%)]",
		line: "h-5 w-0.5",
	},
	{
		axes: ["y"],
		area: "inset-6 [clip-path:polygon(0_0,50%_50%,100%_0,100%_100%,50%_50%,0_100%)]",
		line: "h-0.5 w-5",
	},
	{ axes: ["x", "y"], area: "left-[33px] top-[33px] size-3.5", line: "size-1.5" },
];

const EDGE_TOOLTIPS = {
	top: {
		pin: __("Pin to top"),
		unpin: __("Pinned to top. Click to unpin"),
		center: __("Pinned to top. Click to center instead"),
		swap: __("Pinned to top. Click to pin to bottom instead"),
	},
	right: {
		pin: __("Pin to right"),
		unpin: __("Pinned to right. Click to unpin"),
		center: __("Pinned to right. Click to center instead"),
		swap: __("Pinned to right. Click to pin to left instead"),
	},
	bottom: {
		pin: __("Pin to bottom"),
		unpin: __("Pinned to bottom. Click to unpin"),
		center: __("Pinned to bottom. Click to center instead"),
		swap: __("Pinned to bottom. Click to pin to top instead"),
	},
	left: {
		pin: __("Pin to left"),
		unpin: __("Pinned to left. Click to unpin"),
		center: __("Pinned to left. Click to center instead"),
		swap: __("Pinned to left. Click to pin to right instead"),
	},
};

const CENTER_TOOLTIPS: Record<string, string[]> = {
	x: [__("Center horizontally"), __("Centered horizontally. Click to pin to left")],
	y: [__("Center vertically"), __("Centered vertically. Click to pin to top")],
	xy: [__("Center"), __("Centered. Click to pin to top left")],
};

const BOTH = "center-xy";
const hovered = ref<string | null>(null);

const controls = computed(() => [
	...EDGES.map(({ side, area, line }) => {
		const pressed = props.pins.axis(axisOf(side)).isPinned(edgeOf(side));
		return {
			key: side,
			area,
			line,
			pressed,
			disabled: false,
			previewed: false,
			tooltip: EDGE_TOOLTIPS[side][edgeAction(side)],
			toggle: () => emit("toggle", side),
		};
	}),
	...CENTERS.map(({ axes, area, line }) => {
		const pressed = axes.every((axis) => props.pins.axis(axis).pin === "center");
		const key = `center-${axes.join("")}`;
		return {
			key,
			area,
			line,
			pressed,
			disabled: props.pins.custom,
			// hovering the dot lights both lines, as it centres both
			previewed: hovered.value === BOTH && key !== BOTH,
			tooltip: props.pins.custom
				? __("Centering is off while the block has its own translate or transform")
				: CENTER_TOOLTIPS[axes.join("")][pressed ? 1 : 0],
			// aria-disabled rather than disabled, so the tooltip still says why
			toggle: () => !props.pins.custom && emit("toggleCenter", axes),
		};
	}),
]);

// the last pin on an axis can't just go, so its bar says what takes its place
function edgeAction(side: Side) {
	const axis = props.pins.axis(axisOf(side));
	const edge = edgeOf(side);
	if (!axis.isPinned(edge)) return "pin";
	if (axis.pin === "stretch") return "unpin";
	return axis.toggled(edge) === "center" ? "center" : "swap";
}
</script>
