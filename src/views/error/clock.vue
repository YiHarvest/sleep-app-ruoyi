<template>
  <div class="clock">
    {{ currentTime }}
  </div>
</template>
<script>
export default {
  name: 'Clock',
  data() {
    return {
      currentTime: ''
    };
  },
  created() {
    this.updateTime();
    this.interval = setInterval(this.updateTime, 1000);
  },
  beforeUnmount() {
    clearInterval(this.interval);
  },
  methods: {
    updateTime() {
      const now = new Date();
      this.currentTime = now.toLocaleTimeString();
    }
  }
};
</script>
<style scoped>
.clock {
  font-size: 2em;
  text-align: center;
  margin-top: 20px;
}
</style>