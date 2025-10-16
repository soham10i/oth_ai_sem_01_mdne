# API Documentation

This document provides a comprehensive list of all APIs available in the Smart City application.

## Auth Module

- **POST /auth/register**: Register a new user.
- **POST /auth/login**: Log in a user and receive an access token.

## House Module

- **POST /houses/add**: Add a new house.
- **GET /houses/fetchAll**: Fetch all houses.
- **GET /houses/fetch/owner**: Fetch houses by owner ID.
- **PUT /houses/update**: Update house details.
- **DELETE /houses/delete**: Delete a house by ID.
- **GET /houses/fetch**: Fetch a house by ID.

## Residents Module

- **POST /residents/add**: Add a new resident.
- **PUT /residents/update**: Update an existing resident.
- **DELETE /residents/delete**: Delete a resident.
- **GET /residents/house**: Fetch all residents for a specific house.

## Mail Module

- **POST /mail/send**: Send a new mail.
- **DELETE /mail/delete/{mail_id}**: Delete a mail by its ID.
- **GET /mail/fetch/{mail_id}**: Fetch details of a mail by its ID.
- **GET /mail/fetch/receiver/{receiver_id}**: Fetch all mails received by a specific user.
- **GET /mail/fetch/sender/{sender_id}**: Fetch all mails sent by a specific user.
- **GET /mail/fetch/unread/receiver**: Fetch all unread mails received by the current user.
- **GET /mail/fetch/unread/sender**: Fetch all unread mails sent by the current user.

## Sensor Module

- **POST /sensor/add**: Add a new sensor.
- **PUT /sensor/update/{sensor_id}**: Update an existing sensor.
- **DELETE /sensor/delete/{sensor_id}**: Delete a sensor.
- **GET /sensor/fetch/{sensor_id}**: Fetch a sensor by its ID.
- **GET /sensor/fetch/house/{house_id}**: Fetch all sensors for a specific house.

## User Module

- **GET /users/profile**: Get the current user's details.
- **PUT /users/update**: Update the current user's details.
- **DELETE /users/delete**: Delete the current user's account.
- **GET /users/all**: Fetch all users (admin only).

## Bill Module

- **POST /bill/calculate_total_amount**: Calculate the total bill amount for a house within a date range.
- **POST /bill/dump_bill_data**: Dump bill data.
- **POST /bill/calculate_and_insert_bills**: Calculate and insert bills.
- **GET /bill/bills/{house_id}**: Get bills by house ID.
- **GET /bill/bills**: Get all bills with optional filters for house_id and user_id.
- **POST /bill/bills/schedule**: Schedule monthly bill generation.

## Calendar Module

- **POST /calendar/calendars**: Create a new calendar.
- **GET /calendar/calendars**: Get all calendars for a user.
- **DELETE /calendar/calendars/{calendar_id}**: Delete a calendar.

## Calendar Event Module

- **POST /calender_event/events**: Create a new event in a calendar.
- **GET /calender_event/events**: Get all events for a calendar.
- **DELETE /calender_event/events/{event_id}**: Delete an event.

## Calendar Event Share Module

- **POST /calender_event_share/events/share**: Share an event with another user.
- **GET /calender_event_share/events/shared**: Get all events shared with a user.
- **PUT /calender_event_share/events/share/{event_share_id}**: Update the access level for a shared event.

## Street Module

- **POST /streets/add**: Add a new street.
- **GET /streets/fetchAll**: Fetch all streets.
- **GET /streets/fetch/{street_id}**: Fetch a street by ID.
- **PUT /streets/update/{street_id}**: Update street details.
- **DELETE /streets/delete/{street_id}**: Delete a street by ID.

## Public Transportation Module

### Bus Stops
- **POST /public_transportation/bus_stops/add**: Add a new bus stop.
- **GET /public_transportation/bus_stops/fetchAll**: Fetch all bus stops.
- **GET /public_transportation/bus_stops/fetch/{bus_stop_id}**: Fetch a bus stop by ID.

### Bus Routes
- **POST /public_transportation/bus_routes/add**: Add a new bus route.
- **GET /public_transportation/bus_routes/fetchAll**: Fetch all bus routes.
- **GET /public_transportation/bus_routes/fetch/{bus_route_id}**: Fetch a bus route by ID.
- **POST /public_transportation/bus_routes/add_stop_to_route**: Add a stop to a bus route.

## Waste Management Module

- **POST /waste_management/add**: Add a new trash bin.
- **GET /waste_management/fetchAll**: Fetch all trash bins.
- **GET /waste_management/fetch/{trash_bin_id}**: Fetch a trash bin by ID.
- **PUT /waste_management/update/{trash_bin_id}**: Update trash bin details.
- **DELETE /waste_management/delete/{trash_bin_id}**: Delete a trash bin by ID.