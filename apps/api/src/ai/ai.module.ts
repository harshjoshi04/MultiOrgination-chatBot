import { join } from 'node:path';

import { Module } from '@nestjs/common';
import { ConfigModule, ConfigService } from '@nestjs/config';
import { ClientsModule, Transport } from '@nestjs/microservices';

import { AiService } from './ai.service';
import { AiController } from './ai.controller';


@Module({
  imports: [
    ClientsModule.registerAsync([
      {
        name: 'CHATBOT_PACKAGE',
        imports: [ConfigModule],
        inject: [ConfigService],
        useFactory: (configService: ConfigService) => ({
          transport: Transport.GRPC,
          options: {
            url: configService.getOrThrow<string>('AI_GRPC_URL'),
            package: 'chatbot.v1',
            protoPath: '/proto/chatbot.proto',
          },
        }),
      },
    ]),
  ],
  controllers: [AiController],
  providers: [AiService],
  exports: [AiService],
})
export class AiModule { }