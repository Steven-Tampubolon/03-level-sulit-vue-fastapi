<script setup lang="ts">
import { onMounted, ref } from "vue";

type Visit = {id: number; customer: string; address: string; priority: number; status: string};
const visits = ref<Visit[]>([]);
const customer = ref("");
const address = ref("");
const priority = ref(2);
const message = ref("");

async function loadVisits() {
  const response = await fetch("/api/visits");
  if (!response.ok) throw new Error("Unable to load visits");
  visits.value = await response.json();
}

async function createVisit() {
  message.value = "";
  const response = await fetch("/api/visits", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({customer: customer.value, address: address.value, priority: priority.value})
  });
  const data = await response.json();
  if (!response.ok) {
    message.value = data.detail?.[0]?.msg || "Could not create visit";
    return;
  }
  visits.value.unshift(data);
  customer.value = "";
  address.value = "";
  message.value = "Visit scheduled";
}

onMounted(() => loadVisits().catch(error => message.value = error.message));
</script>

<template>
  <main class="layout">
    <aside><div class="mark">FS</div><p>FIELD SERVICE</p><nav><a class="active">Overview</a><a>Schedule</a><a>Customers</a></nav><small>OPERATIONS PORTAL</small></aside>
    <section class="content">
      <header><div><span class="muted">MONDAY, FIELD OPERATIONS</span><h1>Service visits</h1><p>Manage upcoming jobs across your field team.</p></div><span class="avatar">OP</span></header>
      <div class="stats"><article><span>All visits</span><strong>{{ visits.length }}</strong></article><article><span>Scheduled</span><strong>{{ visits.filter(v => v.status === 'scheduled').length }}</strong></article><article><span>Completed</span><strong>{{ visits.filter(v => v.status === 'completed').length }}</strong></article></div>
      <div class="columns">
        <section class="card"><h2>Visit schedule</h2><div v-for="visit in visits" :key="visit.id" class="visit"><div><strong>{{ visit.customer }}</strong><p>{{ visit.address }}</p></div><span class="pill">{{ visit.status }}</span></div></section>
        <section class="card form"><h2>New field job</h2><label>Customer<input v-model="customer" placeholder="Customer name"></label><label>Address<input v-model="address" placeholder="Street address"></label><label>Priority<select v-model.number="priority"><option :value="1">High</option><option :value="2">Normal</option><option :value="3">Low</option></select></label><button @click="createVisit">Schedule visit</button><p class="message">{{ message }}</p></section>
      </div>
    </section>
  </main>
</template>
