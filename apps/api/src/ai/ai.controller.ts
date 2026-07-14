import { Body, Controller, Get, Post } from '@nestjs/common';
import { firstValueFrom } from 'rxjs';

import { AiService } from './ai.service';

@Controller('ai')
export class AiController {
    constructor(private readonly aiService: AiService) { }

    @Get('health')
    async health() {
        return await firstValueFrom(this.aiService.health());
    }

    @Post("chat")
    async chat(
        @Body() body: { message: string }
    ) {
        return await firstValueFrom(this.aiService.Chat(body.message))
    }
}