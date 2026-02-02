<script setup>

import { ref, onMounted } from "vue";

const imgs = ref([]);
let hashkey;

function getNewest() {
  fetch("http://localhost:3000/latest", {
    headers: {
      'Access-Control-Allow-Origin': '*'
    }
  }).then((r) => {
    r.json().then((a) => {
      console.dir(a);
      const filelist = a.a;
      hashkey = a.b;
      imgs.value = filelist.map((i) => ({ src: i, keep: true }));

    })
  })
}

let cooldown = false;

function onKeydown(event) {
  if (event.key === "Enter") {
    if (!cooldown) {
      cooldown = true; 
      submit();
    }
  }
}

function removecooldown() {
  cooldown = false;
}

onMounted(() => {
  document.addEventListener("keydown", onKeydown);
  document.addEventListener("keyup", removecooldown);
  getNewest();

});

function submit() {

  if (imgs.value.length === imgs.value.filter((i) => !i.keep).length) {
    return;
  }

  fetch("http://localhost:3000/submit", {
    headers: {
      'Accept': 'application/json',
      'Content-Type': 'application/json'
    },
    method: "POST",
    body: JSON.stringify({
      hashkey,
      remove: imgs.value.filter((i) => !i.keep).map((i) => i.src)
    })
  }).then((s) => {
    getNewest();
  })
}


</script>

<template>
  <button @click="submit"> Submit Kill Order</button>
  <div style="display: flex; flex-wrap: wrap; max-height: 50vh;">
    <div style="flex-grow: 10; max-width: 45vw;" v-for="img in imgs" >

      <img :src="`http://localhost:3000${img.src}`" style="max-width: 100%; max-height: 50vh;"
        :style="!img.keep ? 'filter: grayscale(100%);' : ''" @click="img.keep = !img.keep">
      <!-- <div style='width: 100%; height: 50vh; background-repeat: no-repeat;background-size:contain;'
        @click="img.keep = !img.keep"
        :style='`background-image:url("http://localhost:3000${img.src}")};`'>
      </div> -->
      <div :style="!img.keep ? 'background: red;' : ''">
        <!-- {{ img.src }} - -->
        {{ img.keep ? "Keep" : "Rename" }}<br>
      </div>
    </div>
  </div>


</template>
