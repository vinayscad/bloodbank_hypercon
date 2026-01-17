import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import BloodDonor
from asgiref.sync import sync_to_async

class DonorCountConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = "donor_updates"
        # Join a group so we can broadcast to everyone at once
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        
        # Send initial count on connect
        count = await sync_to_async(BloodDonor.objects.count)()
        await self.send(text_data=json.dumps({'count': count}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    # This handles the message sent from the View
    async def update_count(self, event):
        await self.send(text_data=json.dumps({'count': event['count']}))