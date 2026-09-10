<script setup lang="ts">
import { useData } from "vitepress";
const { frontmatter } = useData();
</script>

<template>
	<h1 class="page-title">{{ frontmatter.title }}</h1>
	<p v-if="frontmatter.description" class="page-deck">{{ frontmatter.description }}</p>
</template>

<style>
.page-title {
	font-size: 32px;
	font-weight: 600;
	line-height: 40px;
	letter-spacing: -0.02em;
	margin: 0 0 8px;
}
.page-deck {
	color: var(--vp-c-text-2);
	font-size: 17px;
	line-height: 26px;
	margin: 0 0 24px;
}
</style>
