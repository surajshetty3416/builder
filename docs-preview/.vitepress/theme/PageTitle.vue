<script setup lang="ts">
import { useData } from "vitepress";
const { frontmatter } = useData();
</script>

<template>
	<h1 class="page-title">{{ frontmatter.title }}</h1>
</template>

<style>
.page-title {
	font-size: 32px;
	font-weight: 600;
	line-height: 40px;
	letter-spacing: -0.02em;
	margin: 0 0 20px;
}
</style>
