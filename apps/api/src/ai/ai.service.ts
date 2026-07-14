import { Inject, Injectable } from '@nestjs/common';
import type { OnModuleInit } from "@nestjs/common"
import type { ClientGrpc } from '@nestjs/microservices';
import { ChatbotService } from 'src/interface/ai.interface';


@Injectable()
export class AiService implements OnModuleInit {
    private chatbotService!: ChatbotService;

    constructor(
        @Inject('CHATBOT_PACKAGE')
        private readonly client: ClientGrpc,
    ) { }

    onModuleInit() {
        this.chatbotService =
            this.client.getService<ChatbotService>('ChatbotService');
    }

    health() {
        return this.chatbotService.Health({});
    }

    Chat(message: string) {
        return this.chatbotService.Chat({ message });
    }
}