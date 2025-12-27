    # The AgentExecutor base class requires the 'cancel' method to be implemented.
    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None: