# App-One Real Estate Management System

A comprehensive real estate management application built for Odoo that provides complete property management, client tracking, and sales order integration.

##  Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Models](#models)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Security](#security)
- [Contributing](#contributing)

##  Overview

App-One is a powerful real estate management system designed to streamline property operations, client management, and sales processes. Built on Odoo's robust framework, it provides an intuitive interface for managing properties, owners, clients, and building information, now complete with visually pleasing reports and interactive Kanban boards.

##  Features

### Core Functionality
- **Property Management**: Complete property lifecycle management from listing to sale.
- **Visual Kanban Board**: Modern, interactive Kanban view for properties displaying dynamic status badges and tags.
- **Professional Property Reports**: High-quality, beautifully structured QWeb PDF reports acting as property brochures containing specs, financials, and contact details.
- **Tagging System**: Fast and flexible property categorization using color-coded tags.
- **Owner Management**: Track property owners with contact information.
- **Client Management**: Manage potential buyers and clients.
- **Building Management**: Handle multi-floor building information.
- **Sales Integration**: Seamless integration with Odoo's sales module.
- **Status Tracking**: Monitor property status (Draft, Pending, Sold) with colored badges.
- **Validation Rules**: Built-in business logic and constraints.

### Advanced Features
- **Mail Integration**: Full email threading and activity tracking.
- **Data Validation**: Automatic validation of property details.
- **Related Fields**: Smart field relationships for efficient data entry.
- **Unique Constraints**: Prevents duplicate property names.
- **Active/Inactive Records**: Soft delete functionality.
- **Role-based Security**: Specialized manager groups to restrict reporting or administrative actions.

##  Models

### Property Model (`property`)
The central model for managing real estate properties with comprehensive details:

**Key Fields:**
- `name`: Property name (unique, required)
- `description`: Detailed property description
- `postcode`: Postal code (required)
- `date_available`: Availability date
- `expected_price`: Expected selling price
- `selling_price`: Actual selling price
- `bedrooms`: Number of bedrooms (cannot be zero)
- `living_area`: Living area in square units
- `facades`: Number of facades
- `garage`: Garage availability (boolean)
- `garden`: Garden availability (boolean)
- `garden_area`: Garden area size
- `garden_orientation`: Garden direction (North/South/East/West)
- `status`: Property status (Draft/Pending/Sold)

**Relationships:**
- `owner_id`: Many-to-one relationship with Owner
- `client_id`: Many-to-one relationship with potential Client
- `line_ids`: One-to-many relationship with PropertyLine
- `tag_ids`: Many-to-many relationship with Tags

### Tags Model (`tags`)
Categorizes properties for quick filtering and visual distinction:

**Key Fields:**
- `name`: Tag name
- `color`: UI color indexing

### Owner Model (`owner`)
Manages property owner information:

**Key Fields:**
- `name`: Owner's name
- `address`: Owner's address
- `phone`: Contact phone number
- `property_ids`: Related properties (one-to-many)

### Client Model (`client`)
Inherits from Owner model to manage potential buyers and clients.

### Building Model (`building`)
Manages building information for multi-unit properties:

**Key Fields:**
- `name`: Building name (required)
- `number_of_floors`: Total number of floors
- `code`: Building code identifier
- `active`: Active status flag

### Sale Order Integration (`sale.order`)
Extends Odoo's sales module with property-specific functionality:

**Key Fields:**
- `property_id`: Related property for the sale order

##  Installation

1. **Prerequisites**
   - Odoo 16.0 or later
   - Python 3.8+
   - PostgreSQL database

2. **Installation Steps**
   ```bash
   # Copy the app-one folder to your Odoo addons directory
   cp -r custom_addons/app-one /path/to/odoo/addons/
   
   # Update the addons list in Odoo
   # Go to Apps > Update Apps List
   
   # Install the module
   # Go to Apps > Search "App-One" > Install
   ```

3. **Post-Installation**
   - Configure user access rights / security groups
   - Set up initial data if required
   - Verify menu items are visible

##  Usage

### Managing Properties

1. **Creating a Property**
   - Navigate to Real Estate > Properties > Create
   - Fill in required fields (name, postcode)
   - Add tags to quickly classify the property
   - Add optional details (bedrooms, living area, etc.)
   - Set garden orientation if applicable
   - Assign an owner

2. **Property Views & Reports**
   - Visualize properties through the new **Kanban interface**.
   - Print a complete, professional **Property Report** directly from the property form view to share with clients.

3. **Property Status Management**
   - **Draft**: Initial state for new properties
   - **Pending**: Property under negotiation
   - **Sold**: Property has been sold (highlighted via colored badges)

4. **Property Validation**
   - System automatically validates bedroom count (cannot be zero)
   - Ensures unique property names
   - Tracks changes with mail threading

### Managing Owners & Clients

1. **Adding Owners**
   - Navigate to Real Estate > Owners > Create
   - Enter owner details (name, address, phone)
   - View associated properties

2. **Owner-Property Relationship**
   - Owners can have multiple properties
   - Property details automatically show owner information
   - Related fields display owner contact details on property forms

### Building Management

1. **Creating Buildings**
   - Navigate to Real Estate > Buildings > Create
   - Enter building name and number of floors
   - Add building code for identification

### Sales Integration

1. **Creating Sales Orders**
   - Create sales orders in the Sales module
   - Link properties to sales orders
   - Track property sales through the sales process

##  Configuration

### Access Rights
The application includes predefined access rights for:
- Property management
- Owner management
- Building management
- Client management
- Specific Managerial oversight groups for administrative workflows

### Customization Options
- Modify property status options
- Add custom fields to models
- Extend validation rules
- Customize views and reports

##  Security

- Role-based access control with explicit constraints on normal vs manager groups
- Model-level security rules
- User-specific permissions
- Audit trail for all changes

##  Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

##  License

This application is part of the Odoo ecosystem and follows Odoo's licensing terms.

##  Support

For support and questions:
- Check Odoo documentation
- Review model constraints and validation rules
- Verify database permissions
- Check log files for errors

---

**Version**: 1.1  
**Compatibility**: Odoo 16.0+  
**Author**: App-One Development Team  
**Last Updated**: 2026