// Framework-independent controller. Consumers render their own approved UI.
export function createTaskState(render) {
  let current=null, disposed=false;
  const publish=(status,data=null,error=null)=>{if(!disposed)render({status,data,error});};
  return {
    async run(task) {
      if(disposed)throw new Error("Controller disposed");
      current?.abort();
      const controller=new AbortController();
      current=controller;
      publish("loading");
      try {
        const data=await task(controller.signal);
        if(current!==controller||controller.signal.aborted||disposed)return;
        publish(data==null||(Array.isArray(data)&&data.length===0)?"empty":"success",data);
      } catch(error) {
        if(current===controller&&!controller.signal.aborted&&!disposed)publish("error",null,error);
      } finally {
        if(current===controller)current=null;
      }
    },
    cancel(){current?.abort();current=null;publish("idle");},
    dispose(){disposed=true;current?.abort();current=null;}
  };
}
