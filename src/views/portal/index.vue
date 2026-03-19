<template>
   <section class="container">
     <div class="guoketitle">
      <img src="~@/assets/portal/guoke.png" alt="">
     </div>
     <div style="width:100%;height:83%;display:flex;align-items:center;justify-content: center;">
        <img src="~@/assets/portal/4444.png" style="width:auto;height:70%;cursor: pointer;" @click="jump('home1')">
        <img src="~@/assets/portal/1111.png" style="width:auto;height:70%;margin-left:3%;cursor: pointer;" @click="jump('school')">
        <img src="~@/assets/portal/2222.png" style="width:auto;height:70%;margin-left:3%;cursor: pointer;" @click="jump('elderlyCare?back=1')">
        <img src="~@/assets/portal/3333.png" style="width:auto;height:70%;cursor: pointer;margin-left:3%;"  @click="jump('intelligenceClass?back=1')">
    </div>
   </section>
</template>

<script>
   
export default {
    name: '',
    data() {
        return {
           
        }
    },
    mounted() {
      
    },
    methods: {
      jump(item){
        this.$router.push(`/${item}`)
      },
      
    },
}
</script>
<style lang="scss">
.container{
  background: url('~@/assets/portal/background.png')no-repeat;
  width:100%;
  height:100%;
  background-size:100% 100%;
  overflow: hidden;
  position: relative;
  .guoketitle{
    display:flex;
    justify-content: center;
    align-items: center;
    margin-top:5%
  }
 
}
@media screen and (min-width: 2500px){
	

	.container{
      zoom: 1.5 !important;
    }
}
</style>
