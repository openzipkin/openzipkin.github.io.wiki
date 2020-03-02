When tracing a data-store client (e.g. database client, messaging broker client) calls, instrumentation only captures client-side--as expected.

Certain data-stores, like [Apache Cassandra](https://cassandra.apache.org/), allow libraries to hook into API calls, opening the opportunity to [enable tracing on the server-side](https://github.com/openzipkin/brave-cassandra/tree/master/cassandra#server).

In the case of message brokers, like RabbitMQ or Kafka, a server-side trace could represent broker-specific actions that could be useful to trace: in the case of RabbitMQ, server-side could be traced to evidence the execution of [routing rules](https://www.rabbitmq.com/tutorials/tutorial-four-python.html).

### Apache Cassandra

- Source code: <https://github.com/openzipkin/brave-cassandra>
- Status: `Supported`

### Apache Kafka

- Status: `Non-supported`

In kafka, for client-side there are interceptors that [Brave is using](github.com/openzipkin-contrib/brave-kafka-interceptor), but for broker-side, it needs something similar to map its behavior. The idea of a "broker interceptor" has [been discussed in the Kafka community](https://www.mail-archive.com/dev@kafka.apache.org/msg103335.html) and the is [a proposal been discussed as well](https://cwiki.apache.org/confluence/display/KAFKA/KIP-388%3A+Add+observer+interface+to+record+request+and+response), but haven't been implemented as part of the project yet--though other sites have been experimenting with this (eg. LinkedIn's fork has the conecept of "observer" <https://github.com/linkedin/kafka/commit/a378c8980af16e3c6d3f6550868ac0fd5a58682e>). 

Without this abstraction it's curenntly difficult to hook into how the kafka cluster works.